#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import socket
import requests
import argparse
import logging
from datetime import datetime

# Configuración de logging
logging.basicConfig(
    filename='pentest_automation.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

COMMON_PORTS = [21, 22, 25, 53, 80, 110, 139, 143, 443, 445, 8080]

def resolve_domain(domain):
    try:
        ip = socket.gethostbyname(domain)
        logging.info(f"[DNS] {domain} -> {ip}")
        return ip
    except socket.gaierror:
        logging.error(f"[DNS] No se pudo resolver {domain}")
        return None

def scan_ports(ip):
    open_ports = []
    print(f"\n[+] Escaneando puertos en {ip}...\n")

    for port in COMMON_PORTS:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((ip, port))
        if result == 0:
            print(f"[OPEN] Puerto {port}")
            open_ports.append(port)
            logging.info(f"[PORT] {ip}:{port} abierto")
        sock.close()

    return open_ports

def check_http_headers(url):
    print(f"\n[+] Analizando cabeceras HTTP en {url}...\n")
    try:
        response = requests.get(url, timeout=5)
        headers = response.headers

        security_headers = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "X-Content-Type-Options",
            "Strict-Transport-Security"
        ]

        for header in security_headers:
            if header in headers:
                print(f"[OK] {header}: {headers[header]}")
            else:
                print(f"[MISSING] {header} no está presente")
                logging.warning(f"[HEADER] {header} faltante en {url}")

        return headers

    except requests.exceptions.RequestException as e:
        logging.error(f"[HTTP] Error al conectar con {url}: {e}")
        return None

def detect_technology(headers):
    print("\n[+] Detectando tecnologías...\n")

    if not headers:
        return

    if "Server" in headers:
        print(f"[INFO] Servidor: {headers['Server']}")

    if "X-Powered-By" in headers:
        print(f"[INFO] Tecnología: {headers['X-Powered-By']}")

def main():
    parser = argparse.ArgumentParser(description="Automatización básica de tareas de pentesting")
    parser.add_argument("-t", "--target", required=True, help="Dominio o IP objetivo")
    parser.add_argument("--url", help="URL completa (ej: https://example.com)")

    args = parser.parse_args()

    print("\n=== Pentest Automation Tool ===\n")

    ip = resolve_domain(args.target)
    if not ip:
        return

    open_ports = scan_ports(ip)

    if args.url:
        headers = check_http_headers(args.url)
        detect_technology(headers)

    print("\n[+] Proceso finalizado\n")

if __name__ == "__main__":
    main()