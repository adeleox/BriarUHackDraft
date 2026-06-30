import socket
import threading
import json
import database
import sqlite3
import os

def decode_url(url_str):
    decoded = ""
    i = 0
    while i < len(url_str):
        if url_str[i] == '%' and i + 2 < len(url_str):
            hex_code = url_str[i+1:i+3]
            decoded += chr(int(hex_code, 16))
            i += 3
        elif url_str[i] == '+':
            decoded += ' '
            i += 1
        else:
            decoded += url_str[i]
            i += 1
    return decoded

def handle_client(client_socket):
    try:
        request_data = client_socket.recv(4096).decode('utf-8')
        if not request_data:
            return
            
        lines = request_data.split("\r\n")
        if len(lines) == 0:
            return
            
        request_line = lines[0].split(" ")
        if len(request_line) < 2:
            return
            
        method = request_line[0]
        path = request_line[1]
        
        headers = {}
        body = ""
        is_body = False
        
        for line in lines[1:]:
            if line == "":
                is_body = True
                continue
            if not is_body:
                parts = line.split(": ", 1)
                if len(parts) == 2:
                    headers[parts[0]] = parts[1]
            else:
                body += line + "\r\n"
                
        body = body.strip()
        
        response = "HTTP/1.1 404 Not Found\r\n\r\nNot Found"

        if path == "/":
            try:
                with open(os.path.join("public", "index.html"), "r", encoding="utf-8") as f:
                    html_content = f.read()
                response = f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n{html_content}"
            except FileNotFoundError:
                response = "HTTP/1.1 404 Not Found\r\n\r\nFile Not Found"
                
        elif path == "/api/players" and method == "GET":
            players = database.get_players()
            player_list = [{"id": p[0], "name": p[1], "goals": p[2], "assists": p[3], "cost": p[4]} for p in players]
            response_body = json.dumps(player_list)
            response = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n{response_body}"

        elif path.startswith("/api/search") and method == "GET":
            query_string = path.split("?q=")[-1] if "?q=" in path else ""
            search_term = decode_url(query_string)
            
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            query = f"SELECT * FROM players WHERE name LIKE '%{search_term}%'"
            try:
                c.execute(query)
                players = c.fetchall()
                player_list = [{"id": p[0], "name": p[1], "goals": p[2], "assists": p[3], "cost": p[4]} for p in players]
                response_body = json.dumps(player_list)
                response = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n{response_body}"
            except Exception:
                response = "HTTP/1.1 500 Internal Server Error\r\n\r\nInternal Server Error"
            conn.close()

        elif path == "/api/user" and method == "GET":
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            c.execute("SELECT balance FROM users WHERE id = 1")
            balance = c.fetchone()[0]
            conn.close()
            response_body = json.dumps({"balance": balance})
            response = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n{response_body}"

        elif path == "/api/team" and method == "GET":
            conn = sqlite3.connect('database.db')
            c = conn.cursor()
            c.execute("SELECT players.name FROM rosters JOIN players ON rosters.player_id = players.id WHERE rosters.user_id = 1")
            team = c.fetchall()
            conn.close()
            team_list = [p[0] for p in team]
            response_body = json.dumps({"team": team_list})
            response = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n{response_body}"

        elif path == "/api/draft" and method == "POST":
            try:
                data = json.loads(body)
                player_id = data.get('player_id')
                cost = data.get('cost')
                
                conn = sqlite3.connect('database.db')
                c = conn.cursor()
                c.execute(f"UPDATE users SET balance = balance - {cost} WHERE id = 1")
                c.execute(f"INSERT INTO rosters (user_id, player_id) VALUES (1, {player_id})")
                conn.commit()
                conn.close()
                
                response = "HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n{\"status\": \"success\"}"
            except Exception:
                response = "HTTP/1.1 400 Bad Request\r\n\r\nBad Request"
            
        client_socket.sendall(response.encode('utf-8'))
    except Exception:
        pass
    finally:
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('127.0.0.1', 8080))
    server.listen(5)
    print("LISTENING ON 127.0.0.1:8080")
    
    while True:
        client_sock, addr = server.accept()
        handler = threading.Thread(target=handle_client, args=(client_sock,))
        handler.start()

if __name__ == '__main__':
    start_server()