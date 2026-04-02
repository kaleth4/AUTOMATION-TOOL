<div align="center">

```
██████╗ ███████╗███╗   ██╗████████╗███████╗███████╗████████╗
██╔══██╗██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝
██████╔╝█████╗  ██╔██╗ ██║   ██║   █████╗  ███████╗   ██║   
██╔═══╝ ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ╚════██║   ██║   
██║     ███████╗██║ ╚████║   ██║   ███████╗███████║   ██║   
╚═╝     ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚══════╝   ╚═╝   
          A U T O M A T I O N   T O O L
```

![Python](https://img.shields.io/badge/Python-3.7+-blue?style=for-the-badge&logo=python&logoColor=white)
![Category](https://img.shields.io/badge/Category-OSINT%20%7C%20Recon-red?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-lightgrey?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Herramienta de automatización para reconocimiento y análisis básico de seguridad web.**  
Escaneo de puertos · DNS · HTTP Headers · Detección de tecnologías · Logging estructurado

</div>

---

## 📌 ¿Qué hace?

| Módulo | Descripción |
|--------|-------------|
| 🔍 **Port Scanner** | Escanea puertos comunes (21, 22, 80, 443, 8080...) e identifica cuáles están abiertos |
| 🌐 **DNS Resolver** | Resuelve el dominio objetivo a su IP real |
| 🛡️ **HTTP Header Check** | Verifica presencia de headers de seguridad críticos (CSP, HSTS, X-Frame-Options...) |
| 🧩 **Tech Detector** | Identifica servidor y tecnologías web expuestas en las respuestas HTTP |
| 📝 **Logger** | Guarda todos los resultados en `pentest_automation.log` con timestamps |

---

## ⚡ Instalación rápida

```bash
# Clonar el repositorio
git clone https://github.com/kaleth4/pentest-automation.git
cd pentest-automation

# Instalar dependencias
pip install requests
```

---

## 🚀 Uso

```bash
# Escaneo básico (solo puertos + DNS)
python3 pentest_tool.py -t example.com

# Escaneo completo con análisis HTTP
python3 pentest_tool.py -t example.com --url https://example.com
```

### Output esperado

```
=== Pentest Automation Tool ===

[+] Escaneando puertos en 93.184.216.34...

[OPEN] Puerto 80
[OPEN] Puerto 443

[+] Analizando cabeceras HTTP en https://example.com...

[OK]      Strict-Transport-Security: max-age=31536000
[MISSING] Content-Security-Policy no está presente
[MISSING] X-Frame-Options no está presente

[+] Detectando tecnologías...

[INFO] Servidor: ECS (dcb/7EA7)

[+] Proceso finalizado
```

---

## 🔐 Buenas prácticas aplicadas

```
✔ Manejo de errores robusto con try/except
✔ Logging estructurado para auditoría (timestamp + nivel)
✔ Timeout en conexiones (evita bloqueos y cuelgues)
✔ Arquitectura modular — fácil de extender
✔ Separación de responsabilidades por función
```

---

## 📈 Roadmap — Próximas mejoras

- [ ] Integración con **Nmap** via subprocess
- [ ] Exportación de resultados en **JSON / HTML**
- [ ] **Crawling** automático de rutas
- [ ] Detección básica de **OWASP Top 10**
- [ ] Integración con **Shodan API**
- [ ] Fuerza bruta controlada con diccionarios
- [ ] Soporte para escaneo de **rangos de IP**

---

## ⚠️ Disclaimer

> Esta herramienta es solo para fines educativos y pruebas en sistemas propios o con autorización explícita.  
> El autor no se responsabiliza por el uso indebido. Úsala éticamente.

---

<div align="center">

**Kaled Corcho** — [github.com/kaleth4](https://github.com/kaleth4)  
`Cybersecurity Analyst Jr.` · `Ethical Hacking` · `Recon & OSINT`

</div>
