# -*- coding: utf-8 -*-
import sys
import os
import re

# We will read the original src/data/questions.ts to extract the existing 60 questions.
# Then we will append the 140 new questions and write everything back.

original_path = "/home/hector/master-antigravity/eng_list_read/src/data/questions.ts"

if not os.path.exists(original_path):
    print(f"Error: original questions file not found at {original_path}")
    sys.exit(1)

with open(original_path, "r", encoding="utf-8") as f:
    original_content = f.read()

# Let's find the array content. We look for the first element which starts with { id: 1, ...
# The array begins after "export const questions: Question[] = ["
match = re.search(r"export const questions: Question\[\] = \[\s*(.*)\s*\];\s*$", original_content, re.DOTALL)
if not match:
    # Try a looser regex
    match = re.search(r"export const questions: Question\[\] = \[\s*(.*)\];?\s*$", original_content, re.DOTALL)

if not match:
    print("Error: Could not extract the original 60 questions from questions.ts using regex.")
    sys.exit(1)

original_questions_text = match.group(1).strip()
# If the last character is a comma, we can strip it, but keeping it is fine as we will join elements with commas.
if original_questions_text.endswith(","):
    original_questions_text = original_questions_text[:-1].strip()

# Now let's define the 140 new questions (IDs 61 to 200).
# 70 Reading questions (61 to 130)
# 70 Listening questions (131 to 200)

new_questions = []

# ==========================================
# READING QUESTIONS (IDs 61-130)
# ==========================================

# EASY READING (61-70)
easy_reading = [
    {
        "id": 61,
        "type": "reading",
        "level": "easy",
        "text": "A web server delivers web pages to clients over the internet using the HTTP or HTTPS protocols. Apache and Nginx are two of the most common web server software packages used globally.",
        "question": "Which protocols are used by web servers to deliver pages to clients?",
        "options": [
            "FTP and SMTP.",
            "HTTP and HTTPS.",
            "SSH and Telnet.",
            "DHCP and DNS."
        ],
        "correctAnswer": 1,
        "explanation": "El texto menciona que los servidores web entregan páginas utilizando los protocolos HTTP o HTTPS.",
        "translation": "Un servidor web entrega páginas web a los clientes a través de internet utilizando los protocolos HTTP o HTTPS. Apache y Nginx son dos de los paquetes de software de servidor web más comunes utilizados a nivel mundial.",
        "vocabulary": [
            {"word": "web server", "translation": "servidor web"},
            {"word": "delivers", "translation": "entrega / sirve"},
            {"word": "globally", "translation": "a nivel mundial / globalmente"}
        ]
    },
    {
        "id": 62,
        "type": "reading",
        "level": "easy",
        "text": "A relational database stores data in tables with pre-defined schemas. It uses Structured Query Language (SQL) for database creation, querying, updating, and administration.",
        "question": "What language is used for administering and querying relational databases?",
        "options": [
            "HTML.",
            "SQL (Structured Query Language).",
            "C++.",
            "JSON."
        ],
        "correctAnswer": 1,
        "explanation": "Las bases de datos relacionales utilizan SQL para la creación, consulta, actualización y administración de datos.",
        "translation": "Una base de datos relacional almacena datos en tablas con esquemas predefinidos. Utiliza el Lenguaje de Consulta Estructurado (SQL) para la creación, consulta, actualización y administración de bases de datos.",
        "vocabulary": [
            {"word": "relational database", "translation": "base de datos relacional"},
            {"word": "querying", "translation": "consultar / realizar consultas"},
            {"word": "tables", "translation": "tablas"}
        ]
    },
    {
        "id": 63,
        "type": "reading",
        "level": "easy",
        "text": "An incremental backup saves only the data that has changed since the last backup operation. This method saves significant storage space and reduces backup times compared to a full backup.",
        "question": "What is the main benefit of an incremental backup?",
        "options": [
            "It deletes old redundant database files.",
            "It saves storage space and reduces backup times.",
            "It restores the entire operating system automatically.",
            "It encrypts all network communication."
        ],
        "correctAnswer": 1,
        "explanation": "La copia de seguridad incremental ahorra espacio de almacenamiento y reduce el tiempo de ejecución al guardar solo los datos modificados desde la última copia.",
        "translation": "Una copia de seguridad incremental guarda únicamente los datos que han cambiado desde la última operación de copia de seguridad. Este método ahorra un espacio de almacenamiento significativo y reduce los tiempos de copia en comparación con una copia de seguridad completa.",
        "vocabulary": [
            {"word": "incremental backup", "translation": "copia de seguridad incremental"},
            {"word": "storage space", "translation": "espacio de almacenamiento"},
            {"word": "compared to", "translation": "en comparación con / frente a"}
        ]
    },
    {
        "id": 64,
        "type": "reading",
        "level": "easy",
        "text": "Phishing is a cyber attack where attackers send fraudulent messages designed to trick users into revealing sensitive data, such as login credentials or financial information.",
        "question": "What is the primary objective of a phishing attack?",
        "options": [
            "To increase network bandwidth.",
            "To trick users into revealing sensitive data like credentials.",
            "To back up the organization's file servers.",
            "To physically steal hardware from the office."
        ],
        "correctAnswer": 1,
        "explanation": "El phishing busca engañar a los usuarios para que revelen información confidencial, como sus credenciales.",
        "translation": "El phishing es un ciberataque en el que los atacantes envían mensajes fraudulentos diseñados para engañar a los usuarios para que revelen datos confidenciales, como credenciales de inicio de sesión o información financiera.",
        "vocabulary": [
            {"word": "phishing", "translation": "pesca de credenciales / phishing"},
            {"word": "trick", "translation": "engañar"},
            {"word": "sensitive data", "translation": "datos confidenciales / sensibles"}
        ]
    },
    {
        "id": 65,
        "type": "reading",
        "level": "easy",
        "text": "A network router is a device that forwards data packets between computer networks. It directs traffic on the internet and ensures data reaches the correct destination IP address.",
        "question": "What is the primary purpose of a network router?",
        "options": [
            "To write source code in TypeScript.",
            "To forward data packets between computer networks.",
            "To cool down the physical servers in the room.",
            "To display web pages to local users."
        ],
        "correctAnswer": 1,
        "explanation": "El router se encarga de redirigir los paquetes de datos entre redes informáticas para que lleguen a su destino.",
        "translation": "Un enrutador (router) de red es un dispositivo que reenvía paquetes de datos entre redes informáticas. Dirige el tráfico en internet y garantiza que los datos lleguen a la dirección IP de destino correcta.",
        "vocabulary": [
            {"word": "router", "translation": "enrutador / router"},
            {"word": "forwards", "translation": "reenvía"},
            {"word": "data packets", "translation": "paquetes de datos"}
        ]
    },
    {
        "id": 66,
        "type": "reading",
        "level": "easy",
        "text": "The IT helpdesk serves as the primary contact point for administrative staff experiencing technical difficulties. Technicians diagnose issues and guide users through basic troubleshooting steps.",
        "question": "Who is the primary contact point for administrative staff with technical issues?",
        "options": [
            "The Director of the Public Administration.",
            "The IT helpdesk.",
            "An external hardware supplier.",
            "The database software compiler."
        ],
        "correctAnswer": 1,
        "explanation": "El helpdesk de TI es el punto de contacto inicial para resolver dificultades técnicas del personal administrativo.",
        "translation": "El servicio de soporte de TI (helpdesk) sirve como el punto de contacto principal para el personal administrativo que experimenta dificultades técnicas. Los técnicos diagnostican los problemas y guían a los usuarios a través de los pasos básicos de solución de problemas.",
        "vocabulary": [
            {"word": "helpdesk", "translation": "soporte técnico / servicio de asistencia"},
            {"word": "troubleshooting", "translation": "solución de problemas / resolución de incidencias"},
            {"word": "difficulties", "translation": "dificultades"}
        ]
    },
    {
        "id": 67,
        "type": "reading",
        "level": "easy",
        "text": "Virtual machines (VMs) are digital emulations of physical computers. They run their own operating systems and applications on top of physical host hardware using a hypervisor software.",
        "question": "What software is used to run virtual machines on physical host hardware?",
        "options": [
            "A database management system.",
            "A hypervisor.",
            "An antivirus scanner.",
            "A simple web browser."
        ],
        "correctAnswer": 1,
        "explanation": "Un hipervisor es el software que permite ejecutar múltiples sistemas operativos en forma de máquinas virtuales sobre un hardware físico.",
        "translation": "Las máquinas virtuales (VM) son emulaciones digitales de ordenadores físicos. Ejecutan sus propios sistemas operativos y aplicaciones sobre el hardware del host físico utilizando un software hipervisor.",
        "vocabulary": [
            {"word": "virtual machines", "translation": "máquinas virtuales"},
            {"word": "hypervisor", "translation": "hipervisor"},
            {"word": "on top of", "translation": "encima de / sobre"}
        ]
    },
    {
        "id": 68,
        "type": "reading",
        "level": "easy",
        "text": "A virtual private network (VPN) establishes a secure, encrypted connection over a public network. It allows remote public servants to access internal administrative systems safely.",
        "question": "What is the benefit of a VPN for remote public servants?",
        "options": [
            "It replaces the need for a physical workstation.",
            "It establishes a secure, encrypted connection to access internal systems safely.",
            "It physically speeds up their home router connection.",
            "It automatically backs up all personal files daily."
        ],
        "correctAnswer": 1,
        "explanation": "La VPN cifra el tráfico de internet, permitiendo al empleado público acceder de forma segura a los sistemas internos desde ubicaciones remotas.",
        "translation": "Una red privada virtual (VPN) establece una conexión segura y cifrada a través de una red pública. Permite a los empleados públicos remotos acceder de forma segura a los sistemas administrativos internos.",
        "vocabulary": [
            {"word": "virtual private network", "translation": "red privada virtual (VPN)"},
            {"word": "encrypted connection", "translation": "conexión cifrada"},
            {"word": "public servants", "translation": "empleados públicos / funcionarios"}
        ]
    },
    {
        "id": 69,
        "type": "reading",
        "level": "easy",
        "text": "Under the ENS regulations, public systems must be categorized based on the impact of a security incident. The levels are Low, Medium, and High, and determine the security controls that must be implemented.",
        "question": "What determines the security controls that must be implemented under the ENS?",
        "options": [
            "The physical size of the data center.",
            "The system categorization based on incident impact (Low, Medium, High).",
            "The salary level of the database administrators.",
            "The overall network bandwidth speed."
        ],
        "correctAnswer": 1,
        "explanation": "El Esquema Nacional de Seguridad (ENS) clasifica los sistemas en categorías (Baja, Media, Alta) según el impacto de los incidentes para definir los controles aplicables.",
        "translation": "Según la normativa del ENS, los sistemas públicos deben categorizarse en función del impacto de un incidente de seguridad. Los niveles son Bajo, Medio y Alto, y determinan los controles de seguridad que deben implantarse.",
        "vocabulary": [
            {"word": "categorized", "translation": "categorizado / clasificado"},
            {"word": "impact", "translation": "impacto"},
            {"word": "ENS regulations", "translation": "normativa del ENS"}
        ]
    },
    {
        "id": 70,
        "type": "reading",
        "level": "easy",
        "text": "The Spanish Ley 39/2015 establishes that public administrations must offer electronic access points. Citizens have the right to communicate with public entities electronically using digital certificates.",
        "question": "How can citizens communicate with public entities electronically under Ley 39/2015?",
        "options": [
            "Only through voice calls.",
            "Using digital certificates.",
            "Via physical postal letters.",
            "Through third-party private messaging systems."
        ],
        "correctAnswer": 1,
        "explanation": "La Ley 39/2015 consagra el derecho a comunicarse electrónicamente usando herramientas de identificación segura, como los certificados digitales.",
        "translation": "La Ley española 39/2015 establece que las administraciones públicas deben ofrecer puntos de acceso electrónico. Los ciudadanos tienen derecho a comunicarse electrónicamente con las entidades públicas utilizando certificados digitales.",
        "vocabulary": [
            {"word": "electronic access points", "translation": "puntos de acceso electrónico"},
            {"word": "citizens", "translation": "ciudadanos"},
            {"word": "digital certificates", "translation": "certificados digitales"}
        ]
    }
]

# MEDIUM READING (71-100)
medium_reading = [
    {
        "id": 71,
        "type": "reading",
        "level": "medium",
        "text": "Multi-Factor Authentication (MFA) requires users to provide two or more verification factors to gain access to administrative portals. This method greatly reduces the risk of password compromised attacks.",
        "question": "What is the primary security advantage of Multi-Factor Authentication (MFA)?",
        "options": [
            "It simplifies the login form interface.",
            "It reduces the risk of password compromised attacks.",
            "It speeds up the processing of database transactions.",
            "It eliminates the need to configure network firewalls."
        ],
        "correctAnswer": 1,
        "explanation": "MFA añade capas adicionales de seguridad, mitigando el riesgo cuando las contraseñas se ven comprometidas.",
        "translation": "La autenticación multifactor (MFA) requiere que los usuarios proporcionen dos o más factores de verificación para acceder a los portales administrativos. Este método reduce en gran medida el riesgo de ataques por contraseñas comprometidas.",
        "vocabulary": [
            {"word": "Multi-Factor Authentication", "translation": "autenticación multifactor"},
            {"word": "compromised", "translation": "comprometido / vulnerado"},
            {"word": "reduces the risk", "translation": "reduce el riesgo"}
        ]
    },
    {
        "id": 72,
        "type": "reading",
        "level": "medium",
        "text": "An incident log in ITIL management records details about service interruptions, including active symptoms, impact levels, affected users, and resolutions. This documentation ensures compliance with service level agreements.",
        "question": "Why is keeping a detailed incident log important under ITIL guidelines?",
        "options": [
            "To calculate server electricity consumption.",
            "To ensure compliance with service level agreements (SLAs).",
            "To physically track the assets in the datacenter.",
            "To reduce the number of helpdesk support technicians."
        ],
        "correctAnswer": 1,
        "explanation": "El registro de incidencias es crucial para demostrar el cumplimiento de los acuerdos de nivel de servicio (SLAs) acordados.",
        "translation": "Un registro de incidencias en la gestión ITIL documenta detalles sobre las interrupciones del servicio, incluidos los síntomas activos, los niveles de impacto, los usuarios afectados y las resoluciones. Esta documentación garantiza el cumplimiento de los acuerdos de nivel de servicio.",
        "vocabulary": [
            {"word": "incident log", "translation": "registro de incidencias"},
            {"word": "compliance", "translation": "cumplimiento / conformidad"},
            {"word": "service level agreements", "translation": "acuerdos de nivel de servicio (SLAs)"}
        ]
    },
    {
        "id": 73,
        "type": "reading",
        "level": "medium",
        "text": "Under the European GDPR, public administrations must carry out a Data Protection Impact Assessment (DPIA) when processing operations are likely to result in a high risk to the rights and freedoms of natural persons.",
        "question": "When is a Data Protection Impact Assessment (DPIA) mandatory under the GDPR?",
        "options": [
            "Every time a minor hardware update is installed.",
            "When processing is likely to result in a high risk to the rights of natural persons.",
            "Only when external cloud services are completely shut down.",
            "When the helpdesk receives more than fifty tickets a day."
        ],
        "correctAnswer": 1,
        "explanation": "La evaluación de impacto (DPIA/EIPD) es obligatoria cuando se prevé un alto riesgo para los derechos y libertades de las personas físicas.",
        "translation": "Según el RGPD europeo, las administraciones públicas deben realizar una Evaluación de Impacto relativa a la Protección de Datos (DPIA) cuando sea probable que las operaciones de tratamiento entrañen un alto riesgo para los derechos y libertades de las personas físicas.",
        "vocabulary": [
            {"word": "DPIA", "translation": "Evaluación de Impacto relativa a la Protección de Datos (EIPD)"},
            {"word": "mandatory", "translation": "obligatorio"},
            {"word": "natural persons", "translation": "personas físicas"}
        ]
    },
    {
        "id": 74,
        "type": "reading",
        "level": "medium",
        "text": "Load balancing distributes incoming network traffic across multiple servers in a cluster. This ensures high availability and prevents any single server from becoming a bottleneck during peak hours.",
        "question": "What is the primary purpose of load balancing in server clusters?",
        "options": [
            "To encrypt all databases with symmetric keys.",
            "To distribute network traffic across multiple servers and ensure high availability.",
            "To replace physical servers with tape backup drives.",
            "To manage user access permissions on domain directories."
        ],
        "correctAnswer": 1,
        "explanation": "El balanceador distribuye la carga para evitar cuellos de botella y garantizar que los servicios sigan disponibles ante alta demanda.",
        "translation": "El equilibrio de carga (load balancing) distribuye el tráfico de red entrante a través de múltiples servidores en un clúster. Esto garantiza una alta disponibilidad y evita que un único servidor se convierta en un cuello de botella durante las horas punta.",
        "vocabulary": [
            {"word": "load balancing", "translation": "equilibrio de carga / balanceo de carga"},
            {"word": "bottleneck", "translation": "cuello de botella"},
            {"word": "peak hours", "translation": "horas punta / de máxima actividad"}
        ]
    },
    {
        "id": 75,
        "type": "reading",
        "level": "medium",
        "text": "Ley 40/2015 on the Legal Regime of the Public Sector requires all public entities to cooperate and share infrastructure. This legal mandate promotes efficiency, reduces spending, and facilitates joint electronic services.",
        "question": "What does Ley 40/2015 require from all public entities to promote efficiency?",
        "options": [
            "To outsource all technical departments to foreign companies.",
            "To cooperate and share physical and electronic infrastructure.",
            "To completely encrypt the internet connection of citizens.",
            "To use only relational databases on-premises."
        ],
        "correctAnswer": 1,
        "explanation": "La Ley 40/2015 regula las relaciones interadministrativas, obligando a cooperar y a compartir infraestructuras y sistemas tecnológicos.",
        "translation": "La Ley 40/2015 de Régimen Jurídico del Sector Público exige que todas las entidades públicas cooperen y compartan infraestructura. Este mandato legal promueve la eficiencia, reduce el gasto y facilita los servicios electrónicos conjuntos.",
        "vocabulary": [
            {"word": "Legal Regime", "translation": "Régimen Jurídico"},
            {"word": "share infrastructure", "translation": "compartir infraestructura"},
            {"word": "legal mandate", "translation": "mandato legal"}
        ]
    },
    {
        "id": 76,
        "type": "reading",
        "level": "medium",
        "text": "Virtual Desktop Infrastructure (VDI) hosts user desktop environments on central servers. VDI allows administrators to enforce security updates and backup policies uniformly for all public employees.",
        "question": "What is an administrative benefit of Virtual Desktop Infrastructure (VDI)?",
        "options": [
            "It increases the local physical storage of workstations.",
            "It allows central enforcement of security updates and backup policies.",
            "It guarantees that local computers never require electricity.",
            "It removes the requirement for database management software."
        ],
        "correctAnswer": 1,
        "explanation": "La infraestructura de escritorios virtuales (VDI) centraliza la gestión, facilitando la aplicación uniforme de políticas de seguridad y copias de seguridad.",
        "translation": "La infraestructura de escritorios virtuales (VDI) aloja los entornos de escritorio de los usuarios en servidores centrales. VDI permite a los administradores aplicar actualizaciones de seguridad y políticas de copia de seguridad de forma uniforme para todos los empleados públicos.",
        "vocabulary": [
            {"word": "Virtual Desktop Infrastructure", "translation": "Infraestructura de escritorios virtuales (VDI)"},
            {"word": "uniformly", "translation": "de forma uniforme / homogénea"},
            {"word": "hosts", "translation": "aloja / hospeda"}
        ]
    },
    {
        "id": 77,
        "type": "reading",
        "level": "medium",
        "text": "A disaster recovery plan (DRP) outlines the steps required to restore critical IT operations after an emergency. The plan defines the Recovery Time Objective (RTO) and Recovery Point Objective (RPO).",
        "question": "Which two metrics are essential definitions inside a disaster recovery plan (DRP)?",
        "options": [
            "DNSSEC and OAuth keys.",
            "Recovery Time Objective (RTO) and Recovery Point Objective (RPO).",
            "Ticketing counts and helpdesk sizes.",
            "Symmetric and asymmetric encryption speeds."
        ],
        "correctAnswer": 1,
        "explanation": "El RTO (tiempo objetivo de recuperación) y el RPO (punto objetivo de recuperación) son las métricas centrales de un plan de recuperación ante desastres.",
        "translation": "Un plan de recuperación ante desastres (DRP) describe los pasos necesarios para restaurar las operaciones críticas de TI después de una emergencia. El plan define el Objetivo de Tiempo de Recuperación (RTO) y el Objetivo de Punto de Recuperación (RPO).",
        "vocabulary": [
            {"word": "disaster recovery plan", "translation": "plan de recuperación ante desastres (DRP)"},
            {"word": "RTO", "translation": "Objetivo de Tiempo de Recuperación"},
            {"word": "RPO", "translation": "Objetivo de Punto de Recuperación"}
        ]
    },
    {
        "id": 78,
        "type": "reading",
        "level": "medium",
        "text": "The Esquema Nacional de Interoperabilidad (ENI) sets the common standards for the Spanish public sector. Its goal is to make sure systems can easily exchange secure documents and data across different regions.",
        "question": "What is the primary goal of the Esquema Nacional de Interoperabilidad (ENI)?",
        "options": [
            "To migrate all administrative databases to external public clouds.",
            "To enable systems to securely exchange documents and data across regions.",
            "To replace human support technicians with automated routing.",
            "To reduce the encryption strength of data in transit."
        ],
        "correctAnswer": 1,
        "explanation": "El ENI tiene como finalidad facilitar la interoperabilidad entre los sistemas de las Administraciones Públicas, garantizando el intercambio seguro de datos.",
        "translation": "El Esquema Nacional de Interoperabilidad (ENI) establece las normas comunes para el sector público español. Su objetivo es garantizar que los sistemas puedan intercambiar fácilmente documentos y datos seguros entre diferentes regiones.",
        "vocabulary": [
            {"word": "interoperabilidad", "translation": "interoperability / interoperabilidad"},
            {"word": "exchange", "translation": "intercambiar"},
            {"word": "standards", "translation": "normas / estándares"}
        ]
    },
    {
        "id": 79,
        "type": "reading",
        "level": "medium",
        "text": "Structured query index optimization is critical for relational databases under high concurrency. Adding indexing keys reduces search query latency from seconds to milliseconds, boosting administrative response.",
        "question": "How does index optimization affect database search query performance?",
        "options": [
            "It increases latency for common queries.",
            "It reduces query latency, boosting response times.",
            "It encrypts the database tables with asymmetric algorithms.",
            "It deletes all backup logs automatically."
        ],
        "correctAnswer": 1,
        "explanation": "La creación y optimización de índices reduce drásticamente el tiempo de consulta (latencia) al buscar datos.",
        "translation": "La optimización de índices de consultas estructuradas es fundamental para las bases de datos relacionales con alta concurrencia. La adición de claves de indexación reduce la latencia de las consultas de búsqueda de segundos a milisegundos, impulsando la respuesta administrativa.",
        "vocabulary": [
            {"word": "optimization", "translation": "optimización"},
            {"word": "latency", "translation": "latencia / retraso"},
            {"word": "concurrency", "translation": "concurrencia / simultaneidad"}
        ]
    },
    {
        "id": 80,
        "type": "reading",
        "level": "medium",
        "text": "Incident prioritization on IT support helps assign resources logically. High-priority tickets correspond to massive system outages, whereas low-priority ones usually involve minor configuration questions.",
        "question": "What determines a high-priority ticket on IT support?",
        "options": [
            "The personal salary of the user filing the ticket.",
            "A massive system outage affecting many users.",
            "A minor configuration question about office suites.",
            "The time of the day the ticket was logged."
        ],
        "correctAnswer": 1,
        "explanation": "Las incidencias se priorizan según su impacto. Las caídas masivas de sistemas críticos reciben prioridad alta.",
        "translation": "La priorización de incidencias en el soporte de TI ayuda a asignar los recursos de forma lógica. Los tickets de alta prioridad corresponden a interrupciones masivas del sistema, mientras que los de baja prioridad suelen implicar preguntas menores de configuración.",
        "vocabulary": [
            {"word": "prioritization", "translation": "priorización"},
            {"word": "outage", "translation": "interrupción del servicio / caída de sistema"},
            {"word": "outages", "translation": "interrupciones / caídas"}
        ]
    },
    {
        "id": 81,
        "type": "reading",
        "level": "medium",
        "text": "Data classification policies categorize electronic files according to their sensitivity. Administrative datasets containing personal citizen identifiers must be marked as highly confidential and encrypted at rest.",
        "question": "What is required for datasets containing personal citizen identifiers under classification policies?",
        "options": [
            "They must be shared publicly on the open data portals immediately.",
            "They must be marked as highly confidential and encrypted at rest.",
            "They must be hosted on local desktops without passwords.",
            "They must not be stored in relational databases."
        ],
        "correctAnswer": 1,
        "explanation": "Los conjuntos de datos con datos de carácter personal identificativos exigen niveles altos de protección y cifrado en reposo.",
        "translation": "Las políticas de clasificación de datos categorizan los archivos electrónicos según su sensibilidad. Los conjuntos de datos administrativos que contienen identificadores personales de ciudadanos deben marcarse como altamente confidenciales y cifrarse en reposo.",
        "vocabulary": [
            {"word": "classification", "translation": "clasificación"},
            {"word": "sensitivity", "translation": "sensibilidad / confidencialidad"},
            {"word": "identifiers", "translation": "identificadores"}
        ]
    },
    {
        "id": 82,
        "type": "reading",
        "level": "medium",
        "text": "A physical access control system in public server rooms uses biometric scanners and proximity cards. This physically blocks unauthorized personnel from approaching critical network racks and SAN storage nodes.",
        "question": "Which of the following is a physical access control mechanism used in server rooms?",
        "options": [
            "A software VPN client.",
            "Biometric scanners and proximity cards.",
            "A structured SQL index optimizer.",
            "An incremental data compression algorithm."
        ],
        "correctAnswer": 1,
        "explanation": "Los escáneres biométricos y las tarjetas de proximidad controlan el acceso físico a las salas de servidores para proteger los racks físicos.",
        "translation": "Un sistema de control de acceso físico en las salas de servidores públicos utiliza escáneres biométricos y tarjetas de proximidad. Esto bloquea físicamente al personal no autorizado para que no se acerque a los racks de red críticos ni a los nodos de almacenamiento SAN.",
        "vocabulary": [
            {"word": "access control", "translation": "control de acceso"},
            {"word": "proximity cards", "translation": "tarjetas de proximidad"},
            {"word": "approaching", "translation": "acercarse a"}
        ]
    },
    {
        "id": 83,
        "type": "reading",
        "level": "medium",
        "text": "A network intrusion prevention system (IPS) continuously scans traffic to detect malicious activities and immediately blocks them. Unlike an IDS, which only warns administrators, the IPS takes active defensive steps.",
        "question": "What is the key functional difference between an IPS and an IDS?",
        "options": [
            "An IPS only works with databases, while IDS works with physical servers.",
            "An IPS takes active defensive actions to block threats, while an IDS only warns/alerts.",
            "An IDS is located on-premises, while IPS is fully cloud-native.",
            "There is no difference; they are identical terms."
        ],
        "correctAnswer": 1,
        "explanation": "El IPS toma medidas activas de bloqueo de tráfico malicioso, mientras que el IDS (Intrusion Detection System) solo detecta y alerta.",
        "translation": "Un sistema de prevención de intrusiones en la red (IPS) escanea continuamente el tráfico para detectar actividades maliciosas y las bloquea inmediatamente. A diferencia de un IDS, que solo advierte a los administradores, el IPS toma medidas defensivas activas.",
        "vocabulary": [
            {"word": "intrusion prevention system", "translation": "sistema de prevención de intrusiones (IPS)"},
            {"word": "intrusion detection system", "translation": "sistema de detección de intrusiones (IDS)"},
            {"word": "warns", "translation": "advierte / alerta"}
        ]
    },
    {
        "id": 84,
        "type": "reading",
        "level": "medium",
        "text": "The ENS establishes three dimensions of security: confidentiality, integrity, availability, authenticity, and traceability. Every public server must log administrative actions to ensure traceability.",
        "question": "Which dimension is guaranteed when public servers log administrative actions?",
        "options": [
            "Bandwidth speed.",
            "Traceability.",
            "Data density.",
            "Processor speed."
        ],
        "correctAnswer": 1,
        "explanation": "El registro de las acciones de los administradores garantiza la trazabilidad (traceability), permitiendo reconstruir quién hizo qué y cuándo.",
        "translation": "El ENS establece las dimensiones de seguridad: confidencialidad, integridad, disponibilidad, autenticidad y trazabilidad. Todo servidor público debe registrar las acciones administrativas para garantizar la trazabilidad.",
        "vocabulary": [
            {"word": "traceability", "translation": "trazabilidad"},
            {"word": "authenticity", "translation": "autenticidad"},
            {"word": "dimensions", "translation": "dimensiones / principios"}
        ]
    },
    {
        "id": 85,
        "type": "reading",
        "level": "medium",
        "text": "In cloud services, Infrastructure as a Service (IaaS) provides raw virtualized hardware, whereas Software as a Service (SaaS) delivers complete end-user applications managed entirely by the cloud vendor.",
        "question": "What is provided under the Software as a Service (SaaS) model?",
        "options": [
            "Raw virtual hard drives and physical server cabinets.",
            "Complete end-user applications managed entirely by the cloud vendor.",
            "Only local backup software scripts.",
            "Network optical fiber connections."
        ],
        "correctAnswer": 1,
        "explanation": "El modelo SaaS ofrece aplicaciones completas listas para el usuario final, gestionadas por el proveedor en la nube.",
        "translation": "En los servicios en la nube, la Infraestructura como Servicio (IaaS) proporciona hardware virtualizado básico, mientras que el Software como Servicio (SaaS) ofrece aplicaciones completas para el usuario final gestionadas en su totalidad por el proveedor de la nube.",
        "vocabulary": [
            {"word": "Software as a Service", "translation": "Software como Servicio (SaaS)"},
            {"word": "vendor", "translation": "proveedor / vendedor"},
            {"word": "raw", "translation": "bruto / básico / crudo"}
        ]
    },
    {
        "id": 86,
        "type": "reading",
        "level": "medium",
        "text": "Network load balancing techniques include Round Robin, which routes traffic sequentially, and Least Connections, which redirects clients to the server that is handling the lowest active workload.",
        "question": "Where does the 'Least Connections' load balancing algorithm route new traffic?",
        "options": [
            "To the physical backup server.",
            "To the server handling the lowest number of active workloads.",
            "To the oldest active network router.",
            "To the main master database server exclusively."
        ],
        "correctAnswer": 1,
        "explanation": "El algoritmo 'Least Connections' envía la nueva conexión al servidor que tenga menor carga activa en ese momento.",
        "translation": "Las técnicas de equilibrio de carga de red incluyen Round Robin, que enruta el tráfico secuencialmente, y Least Connections (Menor número de conexiones), que redirige a los clientes al servidor que está gestionando la menor carga de trabajo activa.",
        "vocabulary": [
            {"word": "Round Robin", "translation": "turno rotativo / Round Robin"},
            {"word": "workload", "translation": "carga de trabajo"},
            {"word": "Least Connections", "translation": "conexiones mínimas / menor número de conexiones"}
        ]
    },
    {
        "id": 87,
        "type": "reading",
        "level": "medium",
        "text": "The Ley 39/2015 requires public entities to maintain an Electronic Office (Sede Electrónica) through which citizens can perform procedures 24 hours a day, 365 days a year, securely.",
        "question": "What must public entities maintain to allow citizens to perform administrative tasks online 24/7?",
        "options": [
            "A physical office open all night.",
            "An Electronic Office (Sede Electrónica).",
            "An email distribution list.",
            "A localized helpdesk phone center."
        ],
        "correctAnswer": 1,
        "explanation": "La Sede Electrónica es la dirección electrónica oficial a través de la cual los ciudadanos acceden a los servicios de la administración a cualquier hora.",
        "translation": "La Ley 39/2015 exige a las entidades públicas mantener una Sede Electrónica a través de la cual los ciudadanos puedan realizar trámites de forma segura las 24 horas del día, los 365 días del año.",
        "vocabulary": [
            {"word": "Electronic Office", "translation": "Sede Electrónica"},
            {"word": "procedures", "translation": "trámites / procedimientos"},
            {"word": "24/7", "translation": "las 24 horas, todos los días"}
        ]
    },
    {
        "id": 88,
        "type": "reading",
        "level": "medium",
        "text": "Virtual Desktop Infrastructure security is enhanced by using non-persistent desktops. Once public servants log off, their session is destroyed and a clean desktop image is restored for the next login.",
        "question": "What happens to a non-persistent virtual desktop session when the user logs off?",
        "options": [
            "It is permanently backed up to the employee's local hard drive.",
            "The session is destroyed and a clean desktop image is restored for the next login.",
            "It is shared publicly on the open administrative network.",
            "It remains active in the background forever."
        ],
        "correctAnswer": 1,
        "explanation": "Los escritorios no persistentes destruyen los cambios del usuario al cerrar sesión, volviendo a una plantilla limpia de sistema operativo.",
        "translation": "La seguridad de la infraestructura de escritorios virtuales se mejora mediante el uso de escritorios no persistentes. Una vez que los empleados públicos cierran sesión, su sesión se destruye y se restaura una imagen limpia de escritorio para el siguiente inicio de sesión.",
        "vocabulary": [
            {"word": "log off", "translation": "cerrar sesión"},
            {"word": "non-persistent", "translation": "no persistente"},
            {"word": "destroyed", "translation": "destruido"}
        ]
    },
    {
        "id": 89,
        "type": "reading",
        "level": "medium",
        "text": "Under GDPR, public entities must document all personal data breaches. If a security incident presents a risk to citizen rights, the Spanish Data Protection Agency (AEPD) must be notified within 72 hours.",
        "question": "What is the official deadline to notify the AEPD of a risky personal data breach?",
        "options": [
            "Within 24 hours.",
            "Within 72 hours.",
            "Within one calendar month.",
            "Only when the annual audit is performed."
        ],
        "correctAnswer": 1,
        "explanation": "El RGPD establece un plazo máximo de 72 horas para notificar una brecha de datos personales a la autoridad de control (AEPD) si supone un riesgo.",
        "translation": "Según el RGPD, las entidades públicas deben documentar todas las violaciones de seguridad de datos personales. Si un incidente de seguridad representa un riesgo para los derechos de los ciudadanos, debe notificarse a la Agencia Española de Protección de Datos (AEPD) en un plazo de 72 horas.",
        "vocabulary": [
            {"word": "breaches", "translation": "brechas / violaciones de seguridad"},
            {"word": "deadline", "translation": "fecha límite / plazo máximo"},
            {"word": "within", "translation": "dentro de / en un plazo de"}
        ]
    },
    {
        "id": 90,
        "type": "reading",
        "level": "medium",
        "text": "A network Demilitarized Zone (DMZ) isolates public-facing servers (like web portals) from the internal private administrative network, preventing direct external access to secure database layers.",
        "question": "What is the primary architectural purpose of a Demilitarized Zone (DMZ)?",
        "options": [
            "To connect client computers directly to local backup systems.",
            "To isolate public-facing servers from the internal private administrative network.",
            "To automatically assign dynamic IP addresses to workstations.",
            "To increase the speed of downloading system updates."
        ],
        "correctAnswer": 1,
        "explanation": "La DMZ aísla los servidores con acceso público de la red interna privada para evitar ataques directos a los servidores de datos.",
        "translation": "Una zona desmilitarizada (DMZ) de red aísla los servidores orientados al público (como los portales web) de la red administrativa privada interna, evitando el acceso externo directo a las capas de bases de datos seguras.",
        "vocabulary": [
            {"word": "demilitarized zone", "translation": "zona desmilitarizada (DMZ)"},
            {"word": "public-facing", "translation": "orientado al público / expuesto al exterior"},
            {"word": "layers", "translation": "capas"}
        ]
    },
    {
        "id": 91,
        "type": "reading",
        "level": "medium",
        "text": "A warm standby server is a database backup system that is kept turned on and periodically synchronized with the primary database. It can take over operations within minutes if the primary node fails.",
        "question": "What is a key characteristic of a warm standby server?",
        "options": [
            "It is kept turned off to save electricity in the datacenter.",
            "It is kept turned on and synchronized periodically to take over operations quickly.",
            "It automatically updates the helpdesk ticket counts.",
            "It replaces the physical firewall security rules entirely."
        ],
        "correctAnswer": 1,
        "explanation": "Un nodo 'warm standby' está encendido y recibe actualizaciones periódicas, pudiendo asumir el rol principal en minutos.",
        "translation": "Un servidor en espera activa intermedia (warm standby) es un sistema de respaldo de base de datos que se mantiene encendido y se sincroniza periódicamente con la base de datos principal. Puede hacerse cargo de las operaciones en pocos minutos si falla el nodo primario.",
        "vocabulary": [
            {"word": "warm standby", "translation": "reserva activa intermedia / espera templada"},
            {"word": "take over", "translation": "hacerse cargo / asumir el control"},
            {"word": "fails", "translation": "falla / cae"}
        ]
    },
    {
        "id": 92,
        "type": "reading",
        "level": "medium",
        "text": "Spanish administrative regulations mandate that all technological projects must incorporate accessibility standards, specifically complying with Web Content Accessibility Guidelines (WCAG) level AA.",
        "question": "Which level of WCAG accessibility compliance is mandated for technological projects?",
        "options": [
            "Level A.",
            "Level AA.",
            "Level AAA.",
            "None, accessibility is entirely optional."
        ],
        "correctAnswer": 1,
        "explanation": "La normativa de la administración pública exige que los portales web cumplan los criterios de accesibilidad del nivel AA.",
        "translation": "La normativa administrativa española exige que todos los proyectos tecnológicos incorporen normas de accesibilidad, cumpliendo específicamente el nivel AA de las Directrices de Accesibilidad para el Contenido Web (WCAG).",
        "vocabulary": [
            {"word": "mandate", "translation": "exigir / ordenar por ley"},
            {"word": "accessibility", "translation": "accesibilidad"},
            {"word": "WCAG guidelines", "translation": "directrices WCAG"}
        ]
    },
    {
        "id": 93,
        "type": "reading",
        "level": "medium",
        "text": "An administrative storage area network (SAN) uses dedicated high-speed switches to connect servers to disk storage arrays, improving file transfer speeds and backup throughput.",
        "question": "What is the primary role of a Storage Area Network (SAN) in public datacenters?",
        "options": [
            "To monitor employees' emails on workstations.",
            "To connect servers to disk storage arrays using high-speed switches.",
            "To translate public IP addresses to internal domains.",
            "To automate the creation of helpdesk support tickets."
        ],
        "correctAnswer": 1,
        "explanation": "Una SAN es una red de almacenamiento dedicada de alta velocidad que conecta servidores a arrays de discos.",
        "translation": "Una red de área de almacenamiento (SAN) administrativa utiliza conmutadores (switches) de alta velocidad dedicados para conectar servidores a matrices de almacenamiento de discos, lo que mejora las velocidades de transferencia de archivos y el rendimiento de las copias de seguridad.",
        "vocabulary": [
            {"word": "Storage Area Network", "translation": "Red de área de almacenamiento (SAN)"},
            {"word": "disk arrays", "translation": "matrices / arrays de discos"},
            {"word": "throughput", "translation": "rendimiento / tasa de transferencia"}
        ]
    },
    {
        "id": 94,
        "type": "reading",
        "level": "medium",
        "text": "Data masking is a cybersecurity technique that obscures sensitive data within databases. It replaces real numbers (like citizen ID numbers) with dummy values, allowing developers to test systems safely.",
        "question": "What is the main benefit of data masking for database developers?",
        "options": [
            "It doubles the size of database indexes.",
            "It obscures sensitive data with dummy values, allowing safe system testing.",
            "It encrypts all local network cards physically.",
            "It automatically schedules full backups."
        ],
        "correctAnswer": 1,
        "explanation": "La enmascaración de datos (data masking) reemplaza datos confidenciales reales con ficticios para que los desarrolladores prueben los sistemas sin vulnerar la privacidad.",
        "translation": "La enmascaración de datos es una técnica de ciberseguridad que oculta los datos confidenciales dentro de las bases de datos. Reemplaza números reales (como los números de identificación de los ciudadanos) con valores ficticios, lo que permite a los desarrolladores probar los sistemas de forma segura.",
        "vocabulary": [
            {"word": "data masking", "translation": "enmascaramiento de datos"},
            {"word": "dummy values", "translation": "valores ficticios / de relleno"},
            {"word": "obscures", "translation": "oculta / enmascara"}
        ]
    },
    {
        "id": 95,
        "type": "reading",
        "level": "medium",
        "text": "The ITIL incident life cycle begins when a user reports a ticket or an automated alert is triggered. It ends only when the incident is resolved and the affected service is confirmed normal.",
        "question": "When does the ITIL incident life cycle officially end?",
        "options": [
            "Immediately when the ticket is logged.",
            "Only when the incident is resolved and normal service is confirmed.",
            "When the backup software completes an incremental run.",
            "When the DPO reviews the security policies."
        ],
        "correctAnswer": 1,
        "explanation": "El ciclo de vida de una incidencia bajo ITIL solo se cierra cuando se soluciona y el servicio vuelve a la normalidad.",
        "translation": "El ciclo de vida de una incidencia ITIL comienza cuando un usuario notifica un ticket o se activa una alerta automatizada. Finaliza únicamente cuando se resuelve la incidencia y se confirma el funcionamiento normal del servicio afectado.",
        "vocabulary": [
            {"word": "life cycle", "translation": "ciclo de vida"},
            {"word": "triggered", "translation": "activado / disparado"},
            {"word": "resolved", "translation": "resuelto"}
        ]
    },
    {
        "id": 96,
        "type": "reading",
        "level": "medium",
        "text": "Virtual private clouds (VPCs) isolate virtual networks within public cloud infrastructure. This allows government departments to build secure networks with custom IP addresses and subnets.",
        "question": "What security capability is provided by Virtual Private Clouds (VPCs) in public clouds?",
        "options": [
            "They physically lock server cabinet doors.",
            "They isolate virtual networks, allowing custom subnets and IP structures.",
            "They replace the need for digital certificates completely.",
            "They automate helpdesk ticket responses using artificial intelligence."
        ],
        "correctAnswer": 1,
        "explanation": "Las VPCs permiten aislar redes virtuales dentro del entorno de nube pública, configurando subredes y cortafuegos propios.",
        "translation": "Las nubes privadas virtuales (VPC) aíslan las redes virtuales dentro de la infraestructura de la nube pública. Esto permite a los departamentos gubernamentales crear redes seguras con subredes y direcciones IP personalizadas.",
        "vocabulary": [
            {"word": "Virtual Private Cloud", "translation": "Nube privada virtual (VPC)"},
            {"word": "isolate", "translation": "aislar"},
            {"word": "subnets", "translation": "subredes"}
        ]
    },
    {
        "id": 97,
        "type": "reading",
        "level": "medium",
        "text": "A denial-of-service (DoS) attack aims to make a service unavailable by flooding it with superfluous requests. Implementing traffic rate limiting at the network edge mitigates this cyber security threat.",
        "question": "How can administrative organizations mitigate Denial-of-Service (DoS) attacks?",
        "options": [
            "By increasing the number of database physical drives.",
            "By implementing traffic rate limiting at the network edge.",
            "By turning off the server room cooling systems.",
            "By writing accessibility guidelines for citizens."
        ],
        "correctAnswer": 1,
        "explanation": "La limitación de tasa (rate limiting) en el borde de red bloquea peticiones superfluas masivas propias de ataques DoS.",
        "translation": "Un ataque de denegación de servicio (DoS) tiene como objetivo hacer que un servicio no esté disponible inundándolo con solicitudes superfluas. La implantación de la limitación de la velocidad del tráfico en el borde de la red mitiga esta amenaza de ciberseguridad.",
        "vocabulary": [
            {"word": "Denial-of-Service", "translation": "Denegación de servicio (DoS)"},
            {"word": "flooding", "translation": "inundar / saturar"},
            {"word": "mitigates", "translation": "mitiga / reduce el impacto"}
        ]
    },
    {
        "id": 98,
        "type": "reading",
        "level": "medium",
        "text": "The LOPDGDD establishes digital rights for Spanish citizens, including the right to digital disconnection in the workplace. It prevents employers from demanding public employees reply to emails outside active hours.",
        "question": "Which right is protected for public employees by the Spanish LOPDGDD?",
        "options": [
            "The right to install personal databases on server racks.",
            "The right to digital disconnection in the workplace.",
            "The right to share confidential records with citizens directly.",
            "The right to bypass firewalls using unauthorized VPNs."
        ],
        "correctAnswer": 1,
        "explanation": "La LOPDGDD protege el derecho a la desconexión digital de los trabajadores públicos para garantizar el respeto de su tiempo de descanso.",
        "translation": "La LOPDGDD establece derechos digitales para los ciudadanos españoles, incluido el derecho a la desconexión digital en el ámbito laboral. Impide a los empleadores exigir a los empleados públicos que respondan correos fuera de su horario activo.",
        "vocabulary": [
            {"word": "LOPDGDD", "translation": "Ley Orgánica de Protección de Datos y Garantía de los Derechos Digitales"},
            {"word": "workplace", "translation": "entorno laboral / lugar de trabajo"},
            {"word": "disconnection", "translation": "desconexión"}
        ]
    },
    {
        "id": 99,
        "type": "reading",
        "level": "medium",
        "text": "A network baseline measures average network performance over time, including latency, jitter, and bandwidth usage. It helps administrators identify security anomalies and incident bottlenecks quickly.",
        "question": "What is the primary utility of a network baseline for administrators?",
        "options": [
            "To double the physical throughput of the fiber connection.",
            "To measure average performance and identify anomalies quickly.",
            "To automate database backups during weekends.",
            "To replace biometric physical access control systems."
        ],
        "correctAnswer": 1,
        "explanation": "La línea base (baseline) permite conocer el rendimiento habitual para detectar anomalías o picos de tráfico sospechosos.",
        "translation": "Una línea base de red mide el rendimiento promedio de la red a lo largo del tiempo, incluyendo la latencia, el jitter y el uso del ancho de banda. Ayuda a los administradores a identificar anomalías de seguridad y cuellos de botella de incidencias rápidamente.",
        "vocabulary": [
            {"word": "baseline", "translation": "línea base / patrón de referencia"},
            {"word": "jitter", "translation": "fluctuación de fase / jitter"},
            {"word": "anomalies", "translation": "anomalías / desviaciones"}
        ]
    },
    {
        "id": 100,
        "type": "reading",
        "level": "medium",
        "text": "A hot site is a fully functional backup data center equipped with real-time synchronized data and redundant hardware, allowing near-instantaneous recovery of administrative operations after a disaster.",
        "question": "What differentiates a hot site from other recovery backup locations?",
        "options": [
            "It is completely cloud-native and requires no physical space.",
            "It is a fully functional backup data center with real-time data sync for near-instant recovery.",
            "It is only active during the winter to save heating energy.",
            "It relies exclusively on helpdesk technicians to manual restore data."
        ],
        "correctAnswer": 1,
        "explanation": "Un 'hot site' (centro de respaldo caliente) está totalmente operativo y sincronizado en tiempo real, permitiendo recuperar el servicio casi al instante.",
        "translation": "Un centro de respaldo caliente (hot site) es un centro de datos de respaldo totalmente funcional, equipado con datos sincronizados en tiempo real y hardware redundante, lo que permite una recuperación casi instantánea de las operaciones administrativas después de un desastre.",
        "vocabulary": [
            {"word": "hot site", "translation": "centro de respaldo caliente / centro activo-activo"},
            {"word": "near-instantaneous", "translation": "casi instantáneo / inmediato"},
            {"word": "redundant hardware", "translation": "hardware redundante"}
        ]
    }
]

# EXAM READING (101-130)
exam_reading = [
    {
        "id": 101,
        "type": "reading",
        "level": "exam",
        "text": "The ENS mandates that High-category administrative systems undergo a formal security audit at least every two years. This independent audit evaluates compliance with technical security guidelines and physical access controls.",
        "question": "How often must High-category public systems undergo a formal security audit under the ENS?",
        "options": [
            "Every six months.",
            "At least every two years.",
            "Only when a data breach occurs.",
            "Every ninety days."
        ],
        "correctAnswer": 1,
        "explanation": "El Esquema Nacional de Seguridad exige realizar una auditoría de seguridad ordinaria externa al menos cada dos años en sistemas clasificados de nivel medio o alto.",
        "translation": "El ENS obliga a que los sistemas administrativos de categoría Alta se sometan a una auditoría formal de seguridad al menos cada dos años. Esta auditoría independiente evalúa el cumplimiento de las directrices técnicas de seguridad y de los controles de acceso físico.",
        "vocabulary": [
            {"word": "undergo", "translation": "someterse a / pasar por"},
            {"word": "security audit", "translation": "auditoría de seguridad"},
            {"word": "ENS mandates", "translation": "el ENS obliga / prescribe"}
        ]
    },
    {
        "id": 102,
        "type": "reading",
        "level": "exam",
        "text": "The Spanish Ley 39/2015 establishes the principle of 'only once' (no aportación de datos). Public administrations cannot require citizens to submit documents that have already been produced by other administrative organs.",
        "question": "What does the 'only once' principle in Ley 39/2015 imply for citizens?",
        "options": [
            "Citizens are only allowed to submit one ticket to helpdesk.",
            "Administrations cannot require documents already submitted to other administrative organs.",
            "Citizens must use only one specific digital certificate.",
            "Databases can only have one index key optimized."
        ],
        "correctAnswer": 1,
        "explanation": "El principio de no aportación de documentos prohíbe exigir documentos elaborados por cualquier administración o que el interesado haya aportado previamente.",
        "translation": "La Ley española 39/2015 establece el principio de 'no aportación de datos' (solamente una vez). Las administraciones públicas no pueden exigir a los ciudadanos que presenten documentos que ya hayan sido elaborados por otros órganos administrativos.",
        "vocabulary": [
            {"word": "only once", "translation": "una sola vez / no aportación"},
            {"word": "submit", "translation": "presentar / entregar"},
            {"word": "administrative organs", "translation": "órganos administrativos"}
        ]
    },
    {
        "id": 103,
        "type": "reading",
        "level": "exam",
        "text": "Database ACID properties (Atomicity, Consistency, Isolation, Durability) guarantee reliable transactions. Isolation ensures that concurrently executing transactions do not interfere with each other, preventing dirty reads.",
        "question": "Which database ACID property prevents concurrently executing transactions from causing dirty reads?",
        "options": [
            "Atomicity.",
            "Isolation.",
            "Consistency.",
            "Durability."
        ],
        "correctAnswer": 1,
        "explanation": "El Aislamiento (Isolation) garantiza que las transacciones concurrentes se ejecuten de forma independiente sin interferencias ni lecturas sucias.",
        "translation": "Las propiedades ACID de las bases de datos (atomicidad, consistencia, aislamiento y durabilidad) garantizan transacciones fiables. El aislamiento asegura que las transacciones que se ejecutan simultáneamente no interfieran entre sí, evitando las lecturas sucias.",
        "vocabulary": [
            {"word": "Isolation", "translation": "Aislamiento (Isolation)"},
            {"word": "reliable", "translation": "fiable / confiable"},
            {"word": "dirty reads", "translation": "lecturas sucias"}
        ]
    },
    {
        "id": 104,
        "type": "reading",
        "level": "exam",
        "text": "DNSSEC (Domain Name System Security Extensions) adds cryptographic signatures to existing DNS records. These signatures ensure authenticity and prevent DNS spoofing attacks on government portals.",
        "question": "What is the primary cybersecurity function of DNSSEC cryptographic signatures?",
        "options": [
            "To encrypt the data transmitted over VPNs.",
            "To ensure DNS record authenticity and prevent DNS spoofing attacks.",
            "To compress backup file sizes dynamically.",
            "To assign dynamic local IP addresses to user systems."
        ],
        "correctAnswer": 1,
        "explanation": "DNSSEC utiliza firmas criptográficas para autenticar las respuestas del DNS y evitar el envenenamiento de caché o ataques de spoofing.",
        "translation": "DNSSEC (Extensiones de Seguridad del Sistema de Nombres de Dominio) añade firmas criptográficas a los registros DNS existentes. Estas firmas garantizan la autenticidad y evitan ataques de suplantación de identidad DNS (spoofing) en los portales gubernamentales.",
        "vocabulary": [
            {"word": "DNSSEC", "translation": "Extensiones de Seguridad de DNS"},
            {"word": "cryptographic signatures", "translation": "firmas criptográficas"},
            {"word": "DNS spoofing", "translation": "suplantación de identidad de DNS / envenenamiento de DNS"}
        ]
    },
    {
        "id": 105,
        "type": "reading",
        "level": "exam",
        "text": "A recovery point objective (RPO) defines the maximum acceptable age of data that can be lost after an outage. An RPO of 4 hours mandates database transaction logs be backed up at least every 4 hours.",
        "question": "What does a Recovery Point Objective (RPO) of 4 hours represent?",
        "options": [
            "The system must be fully restored within 4 hours of an outage.",
            "No more than 4 hours of generated database transactions can be lost.",
            "The database server must use at least 4 redundant processor nodes.",
            "Citizens are restricted from logging procedures for 4 hours."
        ],
        "correctAnswer": 1,
        "explanation": "El RPO define la cantidad máxima de datos (en tiempo) que la organización tolera perder. RPO de 4h significa que la última copia de seguridad no debe tener más de 4h.",
        "translation": "El objetivo de punto de recuperación (RPO) define la antigüedad máxima aceptable de los datos que pueden perderse tras una interrupción. Un RPO de 4 horas exige que se realicen copias de seguridad de los registros de transacciones de la base de datos al menos cada 4 horas.",
        "vocabulary": [
            {"word": "Recovery Point Objective", "translation": "Objetivo de Punto de Recuperación (RPO)"},
            {"word": "maximum acceptable age", "translation": "antigüedad máxima aceptable"},
            {"word": "outage", "translation": "interrupción / caída de servicio"}
        ]
    },
    {
        "id": 106,
        "type": "reading",
        "level": "exam",
        "text": "The Esquema Nacional de Seguridad (ENS) outlines that administrative systems must isolate critical environments. Development, testing, and production environments must run on separate virtual or physical infrastructures.",
        "question": "What infrastructure segregation is mandated by the ENS for software development lifecycle?",
        "options": [
            "All developers must share active production database logins.",
            "Development, testing, and production environments must run on separate infrastructures.",
            "All environments must share a single virtual machine hypervisor node.",
            "No segregation is required; a single local system is recommended."
        ],
        "correctAnswer": 1,
        "explanation": "El ENS exige la segregación de entornos críticos de desarrollo, pruebas y producción para evitar fallos de seguridad o modificaciones accidentales de datos en producción.",
        "translation": "El Esquema Nacional de Seguridad (ENS) señala que los sistemas administrativos deben aislar los entornos críticos. Los entornos de desarrollo, pruebas y producción deben ejecutarse en infraestructuras virtuales o físicas independientes.",
        "vocabulary": [
            {"word": "segregation", "translation": "segregación / separación"},
            {"word": "lifecycle", "translation": "ciclo de vida"},
            {"word": "separate infrastructures", "translation": "infraestructuras independientes"}
        ]
    },
    {
        "id": 107,
        "type": "reading",
        "level": "exam",
        "text": "Under Ley 39/2015, if an administrative procedure is initiated electronically, the notification of administrative resolutions must be done electronically, except in cases where the citizen has opted for a physical method.",
        "question": "Where must administrative resolutions be notified if a procedure is started electronically?",
        "options": [
            "Only through local physical notice boards.",
            "Electronically, unless the citizen explicitly selected a physical notification method.",
            "Exclusively via public newspaper announcements.",
            "Resolutions do not require notifications under Ley 39/2015."
        ],
        "correctAnswer": 1,
        "explanation": "Las notificaciones se practicarán preferentemente por medios electrónicos. Si el trámite inició electrónicamente, la resolución se notificará de la misma forma salvo elección distinta del ciudadano.",
        "translation": "Con arreglo a la Ley 39/2015, si un procedimiento administrativo se inicia por vía electrónica, la notificación de las resoluciones administrativas debe realizarse por vía electrónica, salvo en los casos en que el ciudadano haya optado por un método físico.",
        "vocabulary": [
            {"word": "administrative resolutions", "translation": "resoluciones administrativas"},
            {"word": "procedures", "translation": "procedimientos / trámites"},
            {"word": "except in cases", "translation": "excepto en casos"}
        ]
    },
    {
        "id": 108,
        "type": "reading",
        "level": "exam",
        "text": "BGP (Border Gateway Protocol) routing vulnerabilities are mitigated by implementing Resource Public Key Infrastructure (RPKI). RPKI allows network administrators to cryptographically verify BGP route advertisements.",
        "question": "How does RPKI improve Border Gateway Protocol (BGP) routing security?",
        "options": [
            "By doubling the internet bandwidth speed of public networks.",
            "By cryptographically verifying BGP route advertisements.",
            "By automatically encrypting local database queries.",
            "By replacing BGP routers with cloud storage nodes."
        ],
        "correctAnswer": 1,
        "explanation": "RPKI es una infraestructura criptográfica que permite autenticar las rutas BGP para evitar el secuestro de IP o desvíos maliciosos.",
        "translation": "Las vulnerabilidades del enrutamiento BGP (Border Gateway Protocol) se mitigan implementando la Infraestructura de Clave Pública de Recursos (RPKI). RPKI permite a los administradores de red verificar criptográficamente los anuncios de ruta BGP.",
        "vocabulary": [
            {"word": "Border Gateway Protocol", "translation": "Protocolo de pasarela de frontera (BGP)"},
            {"word": "route advertisements", "translation": "anuncios de ruta"},
            {"word": "vulnerabilities", "translation": "vulnerabilidades"}
        ]
    },
    {
        "id": 109,
        "type": "reading",
        "level": "exam",
        "text": "Incident response plans under ENISA guidelines divide the process into six phases: Preparation, Identification, Containment, Eradication, Recovery, and Lessons Learned, to ensure structured resolution.",
        "question": "What is the final phase of an incident response process according to ENISA guidelines?",
        "options": [
            "Preparation.",
            "Lessons Learned.",
            "Containment.",
            "Eradication."
        ],
        "correctAnswer": 1,
        "explanation": "La fase final del ciclo de respuesta a incidentes es Lecciones Aprendidas ('Lessons Learned'), clave para retroalimentar la seguridad futura.",
        "translation": "Los planes de respuesta a incidentes según las directrices de ENISA dividen el proceso en seis fases: Preparación, Identificación, Contención, Erradicación, Recuperación y Lecciones Aprendidas, para garantizar una resolución estructurada.",
        "vocabulary": [
            {"word": "incident response", "translation": "respuesta a incidentes"},
            {"word": "eradication", "translation": "erradicación"},
            {"word": "lessons learned", "translation": "lecciones aprendidas"}
        ]
    },
    {
        "id": 110,
        "type": "reading",
        "level": "exam",
        "text": "A database cluster with multi-master replication allows active write operations on all database nodes. In contrast, primary-replica replication only allows write operations on a single master node.",
        "question": "What is a main capability of a multi-master replication database cluster?",
        "options": [
            "It restricts write operations exclusively to local backup tape drives.",
            "It allows active write operations to be performed on all database nodes.",
            "It automatically rotates the public keys of firewalls.",
            "It deletes old indexes to save storage space."
        ],
        "correctAnswer": 1,
        "explanation": "La replicación multi-maestro (multi-master) permite que se realicen operaciones de escritura directamente en cualquiera de los nodos del clúster de base de datos.",
        "translation": "Un clúster de base de datos con replicación multimaestro permite realizar operaciones de escritura activas en todos los nodos de la base de datos. Por el contrario, la replicación de réplica primaria solo permite operaciones de escritura en un único nodo maestro.",
        "vocabulary": [
            {"word": "multi-master replication", "translation": "replicación multimaestro"},
            {"word": "in contrast", "translation": "por el contrario / a diferencia de"},
            {"word": "nodes", "translation": "nodos"}
        ]
    },
    {
        "id": 111,
        "type": "reading",
        "level": "exam",
        "text": "The LOPDGDD establishes that personal data processing must be restricted strictly to the purpose declared to citizens. Utilizing administrative records for unrelated purposes without explicit legal consent violates LOPDGDD.",
        "question": "What is considered a violation of the Spanish LOPDGDD regarding administrative data processing?",
        "options": [
            "Using encrypted communication over VPN systems.",
            "Utilizing personal records for unrelated purposes without explicit legal consent.",
            "Performing weekly incremental backups of database files.",
            "Configuring access biometric scanners in data centers."
        ],
        "correctAnswer": 1,
        "explanation": "La Ley prohíbe tratar los datos personales recopilados para fines distintos de aquellos que motivaron su recogida inicial sin mediar consentimiento explícito o habilitación legal.",
        "translation": "La LOPDGDD establece que el tratamiento de datos personales debe restringirse estrictamente a la finalidad declarada a los ciudadanos. Utilizar registros administrativos para fines no relacionados sin consentimiento legal explícito infringe la LOPDGDD.",
        "vocabulary": [
            {"word": "purpose", "translation": "finalidad / propósito"},
            {"word": "consent", "translation": "consentimiento"},
            {"word": "violates LOPDGDD", "translation": "infringe / vulnera la LOPDGDD"}
        ]
    },
    {
        "id": 112,
        "type": "reading",
        "level": "exam",
        "text": "Network load balancing using Virtual Router Redundancy Protocol (VRRP) ensures high network reliability. VRRP groups multiple hardware routers into a single virtual router share, providing instant backup failover.",
        "question": "Which protocol groups multiple routers into a single virtual IP share to ensure instant failover?",
        "options": [
            "DNSSEC.",
            "VRRP (Virtual Router Redundancy Protocol).",
            "BGP.",
            "ITIL."
        ],
        "correctAnswer": 1,
        "explanation": "El protocolo VRRP agrupa varios routers físicos en un router virtual con IP común para garantizar conmutación automática de red.",
        "translation": "El equilibrio de carga de red mediante el protocolo de redundancia de enrutadores virtuales (VRRP) garantiza una alta confiabilidad de la red. VRRP agrupa múltiples enrutadores de hardware en un único recurso de enrutador virtual compartido, lo que proporciona una conmutación por error de respaldo instantánea.",
        "vocabulary": [
            {"word": "VRRP", "translation": "Protocolo de redundancia de enrutadores virtuales"},
            {"word": "failover", "translation": "conmutación por error / tolerancia a fallos"},
            {"word": "reliability", "translation": "confiabilidad / fiabilidad"}
        ]
    },
    {
        "id": 113,
        "type": "reading",
        "level": "exam",
        "text": "Ley 39/2015 establishes that public administrative registries must be fully interoperable. Every administrative registration office must record digital copies of all incoming physical submissions to ensure traceability.",
        "question": "What must registration offices do with physical submissions under Ley 39/2015?",
        "options": [
            "Reject them completely and demand citizens use personal email lists.",
            "Create digital copies and record them in an interoperable registry.",
            "Store them in locked server racks for 90 days before deleting.",
            "Deliver them to database administrators directly."
        ],
        "correctAnswer": 1,
        "explanation": "Las oficinas de registro digitalizan los documentos físicos que presentan los interesados en papel para incorporarlos al expediente administrativo electrónico.",
        "translation": "La Ley 39/2015 establece que los registros administrativos públicos deben ser plenamente interoperables. Cada oficina de registro administrativo debe registrar copias digitales de todas las presentaciones físicas entrantes para garantizar la trazabilidad.",
        "vocabulary": [
            {"word": "submissions", "translation": "presentaciones / solicitudes"},
            {"word": "interoperable", "translation": "interoperable"},
            {"word": "registries", "translation": "registros"}
        ]
    },
    {
        "id": 114,
        "type": "reading",
        "level": "exam",
        "text": "The ENS security control framework enforces cryptography as a key control. Sensitive data in transit must be protected using verified cryptographic algorithms and modern TLS version 1.3 encryption protocols.",
        "question": "Which encryption protocol version is recommended for protecting administrative data in transit?",
        "options": [
            "Symmetric AES-256.",
            "TLS version 1.3.",
            "DNSSEC 1.0.",
            "Any legacy WEP version."
        ],
        "correctAnswer": 1,
        "explanation": "Para proteger los datos en tránsito, el ENS promueve el uso de canales cifrados seguros mediante protocolos modernos como TLS 1.3.",
        "translation": "El marco de control de seguridad del ENS impone la criptografía como un control clave. Los datos sensibles en tránsito deben protegerse utilizando algoritmos criptográficos verificados y protocolos de cifrado TLS modernos versión 1.3.",
        "vocabulary": [
            {"word": "data in transit", "translation": "datos en tránsito / movimiento"},
            {"word": "enforces", "translation": "impone / obliga"},
            {"word": "framework", "translation": "marco / estructura"}
        ]
    },
    {
        "id": 115,
        "type": "reading",
        "level": "exam",
        "text": "OAuth 2.0 is an authorization framework that allows third-party applications to access administrative API resources on behalf of citizens, using secure JSON Web Tokens (JWT) instead of sharing credentials.",
        "question": "What mechanism does OAuth 2.0 utilize to grant access to API resources without sharing credentials?",
        "options": [
            "Biometric biometric scanners in office buildings.",
            "Secure JSON Web Tokens (JWT).",
            "Incremental backup script codes.",
            "Symmetric database replication algorithms."
        ],
        "correctAnswer": 1,
        "explanation": "OAuth 2.0 permite la delegación de acceso seguro mediante tokens firmados (como JWT) sin que el usuario revele sus contraseñas a la aplicación cliente.",
        "translation": "OAuth 2.0 es un marco de autorización que permite a aplicaciones de terceros acceder a recursos de API administrativos en nombre de los ciudadanos, utilizando JSON Web Tokens (JWT) seguros en lugar de compartir credenciales.",
        "vocabulary": [
            {"word": "authorization framework", "translation": "marco de autorización"},
            {"word": "on behalf of", "translation": "en nombre de"},
            {"word": "JSON Web Tokens", "translation": "tokens web JSON (JWT)"}
        ]
    },
    {
        "id": 116,
        "type": "reading",
        "level": "exam",
        "text": "A cold site is a disaster recovery location with basic mechanical and electrical infrastructure, but no installed computer hardware or active database backups. It takes weeks to make a cold site operational.",
        "question": "What is the typical time required to make a recovery 'cold site' operational?",
        "options": [
            "A few minutes.",
            "Several weeks.",
            "Near-instantaneous.",
            "No time, it is always active."
        ],
        "correctAnswer": 1,
        "explanation": "El 'cold site' es el tipo de centro de respaldo más lento. Solo ofrece espacio físico y acometidas de energía/red; instalar los servidores y restaurar datos requiere semanas.",
        "translation": "Un centro de respaldo frío (cold site) es una ubicación de recuperación ante desastres con infraestructura mecánica y eléctrica básica, pero sin hardware informático instalado ni copias de seguridad de bases de datos activas. Se necesitan semanas para que un centro de respaldo frío esté operativo.",
        "vocabulary": [
            {"word": "cold site", "translation": "centro de respaldo frío / espacio de reserva pasivo"},
            {"word": "mechanical infrastructure", "translation": "infraestructura mecánica"},
            {"word": "weeks", "translation": "semanas"}
        ]
    },
    {
        "id": 117,
        "type": "reading",
        "level": "exam",
        "text": "Spanish administrative regulations require the reuse of technology systems across departments. Public entities must consult the directory 'CTTI' and 'PORTAL DE ADMINISTRACIÓN ELECTRÓNICA' before buying new software.",
        "question": "What must public entities do before purchasing new proprietary administrative software?",
        "options": [
            "Consult existing directories of reusable administrative systems.",
            "Outsource their entire technical helpdesk to cloud providers.",
            "Back up their active databases using symmetric keys.",
            "Ask local citizens to write security policies."
        ],
        "correctAnswer": 1,
        "explanation": "El principio de reutilización tecnológica obliga a consultar si existen soluciones previas y operativas en los directorios de la administración electrónica antes de adquirir nuevo software.",
        "translation": "La normativa administrativa española exige la reutilización de los sistemas tecnológicos entre departamentos. Las entidades públicas deben consultar el directorio correspondiente antes de comprar nuevo software propietario.",
        "vocabulary": [
            {"word": "reuse", "translation": "reutilización"},
            {"word": "public sector", "translation": "sector público"},
            {"word": "purchasing", "translation": "comprar / adquirir"}
        ]
    },
    {
        "id": 118,
        "type": "reading",
        "level": "exam",
        "text": "The Recovery Time Objective (RTO) defines the maximum tolerable duration of a service interruption. An RTO of 2 hours indicates that critical systems must be fully functional within 2 hours of a disaster.",
        "question": "What does a Recovery Time Objective (RTO) of 2 hours mean for an organization?",
        "options": [
            "Symmetric backups must be completed every 2 hours.",
            "Systems must be fully restored and operational within 2 hours of an outage.",
            "Database logs are restricted to 2 active nodes.",
            "The ticketing helpdesk must resolve all incidents within 2 hours."
        ],
        "correctAnswer": 1,
        "explanation": "El RTO es el tiempo máximo tolerable para recuperar el funcionamiento normal de un sistema o servicio informático tras un fallo o desastre.",
        "translation": "El objetivo de tiempo de recuperación (RTO) define la duración máxima tolerable de la interrupción de un servicio. Un RTO de 2 horas indica que los sistemas críticos deben estar plenamente operativos en un plazo de 2 horas tras un desastre.",
        "vocabulary": [
            {"word": "Recovery Time Objective", "translation": "Objetivo de Tiempo de Recuperación (RTO)"},
            {"word": "tolerable duration", "translation": "duración tolerable"},
            {"word": "restored", "translation": "restaurado / recuperado"}
        ]
    },
    {
        "id": 119,
        "type": "reading",
        "level": "exam",
        "text": "In relational databases, database replication lag refers to the time delay between write operations on the primary master database and when those changes are completely written on read-only replicas.",
        "question": "What does database replication lag measure?",
        "options": [
            "The physical bandwidth speed between local workstations.",
            "The time delay for changes on the master database to be written on replicas.",
            "The percentage of helpdesk tickets resolved in a single hour.",
            "The cryptographic signature strength of DNSSEC records."
        ],
        "correctAnswer": 1,
        "explanation": "El retraso de replicación (replication lag) mide la diferencia de tiempo entre una inserción/edición en el nodo maestro y su propagación a los nodos réplica.",
        "translation": "En las bases de datos relacionales, el retraso de replicación de la base de datos se refiere al retardo de tiempo entre las operaciones de escritura en la base de datos maestra primaria y el momento en que esos cambios se escriben por completo en las réplicas de sólo lectura.",
        "vocabulary": [
            {"word": "replication lag", "translation": "retraso / latencia de replicación"},
            {"word": "time delay", "translation": "retardo de tiempo / demora"},
            {"word": "read-only replicas", "translation": "réplicas de solo lectura"}
        ]
    },
    {
        "id": 120,
        "type": "reading",
        "level": "exam",
        "text": "Under the ENS guidelines, every security event log must contain: the exact timestamp of the action, the identifier of the actor, the specific command executed, and the final result of the operation.",
        "question": "Which element is a mandatory part of every security event log under ENS guidelines?",
        "options": [
            "The salary level of the database developer.",
            "The exact timestamp, actor identifier, command, and result of the operation.",
            "The local helpdesk ticket queue size.",
            "The physical fiber connection length of the router."
        ],
        "correctAnswer": 1,
        "explanation": "Los registros de eventos exigidos por el ENS deben ser completos e inalterables, recogiendo fecha y hora, identidad del actor, acción realizada y resultado.",
        "translation": "Según las directrices del ENS, cada registro de eventos de seguridad debe contener: la marca de tiempo exacta de la acción, el identificador del autor, el comando específico ejecutado y el resultado final de la operación.",
        "vocabulary": [
            {"word": "timestamp", "translation": "marca de tiempo / fecha y hora"},
            {"word": "event log", "translation": "registro de eventos / log de eventos"},
            {"word": "mandatory", "translation": "obligatorio"}
        ]
    },
    {
        "id": 121,
        "type": "reading",
        "level": "exam",
        "text": "Spanish Ley 40/2015 establishes that public sector entities must use electronic signatures to sign administrative resolutions. These signatures require qualified digital certificates issued by trusted authorities.",
        "question": "What is required to validate electronic signatures in administrative resolutions under Ley 40/2015?",
        "options": [
            "A physical hand-signed scan.",
            "A qualified digital certificate issued by a trusted authority.",
            "An incremental backup log code.",
            "A simple text signature in email headers."
        ],
        "correctAnswer": 1,
        "explanation": "Las firmas electrónicas de los empleados públicos requieren del uso de certificados calificados (reconocidos) provistos por prestadores de servicios de confianza acreditados.",
        "translation": "La Ley española 40/2015 establece que las entidades del sector público deben utilizar firmas electrónicas para firmar las resoluciones administrativas. Estas firmas requieren certificados digitales cualificados emitidos por autoridades de confianza.",
        "vocabulary": [
            {"word": "electronic signatures", "translation": "firmas electrónicas"},
            {"word": "trusted authorities", "translation": "autoridades de confianza / prestadores acreditados"},
            {"word": "qualified certificates", "translation": "certificados cualificados"}
        ]
    },
    {
        "id": 122,
        "type": "reading",
        "level": "exam",
        "text": "Network security audits under ENS High profile include penetration testing. This practice simulates attacks to discover vulnerabilities, verify firewall routing logic, and test incident containment capabilities.",
        "question": "What is simulated during a penetration test in ENS security audits?",
        "options": [
            "A physical disaster affecting datacenter cooling systems.",
            "Active cyber attacks to discover vulnerabilities and test containment.",
            "A backup database replication failure.",
            "A high volume of helpdesk tickets logged by users."
        ],
        "correctAnswer": 1,
        "explanation": "Las pruebas de penetración simulan ataques cibernéticos reales para identificar fallos y evaluar los planes de contención del ENS.",
        "translation": "Las auditorías de seguridad del ENS de perfil Alto incluyen pruebas de penetración. Esta práctica simula ataques para descubrir vulnerabilidades, verificar la lógica de enrutamiento del cortafuegos y probar las capacidades de contención de incidentes.",
        "vocabulary": [
            {"word": "penetration testing", "translation": "pruebas de penetración (pentesting)"},
            {"word": "containment", "translation": "contención"},
            {"word": "discover", "translation": "descubrir / identificar"}
        ]
    },
    {
        "id": 123,
        "type": "reading",
        "level": "exam",
        "text": "Under the European GDPR, public servants must respect data minimization. Administrations can only collect personal data that is strictly adequate, relevant, and limited to what is necessary for declared procedures.",
        "question": "What does the data minimization principle require from public administrations?",
        "options": [
            "To delete all backup files within 24 hours.",
            "To collect only personal data that is strictly adequate and necessary for the declared purpose.",
            "To use only symmetric encryption keys for all datasets.",
            "To host databases in private VPC clouds only."
        ],
        "correctAnswer": 1,
        "explanation": "El principio de minimización de datos exige tratar únicamente los datos personales indispensables para llevar a cabo la finalidad prevista.",
        "translation": "Según el RGPD europeo, los empleados públicos deben respetar la minimización de datos. Las administraciones sólo pueden recopilar datos personales que sean estrictamente adecuados, pertinentes y limitados a lo necesario para los procedimientos declarados.",
        "vocabulary": [
            {"word": "data minimization", "translation": "minimización de datos"},
            {"word": "relevant", "translation": "pertinente / relevante"},
            {"word": "limited to", "translation": "limitado a"}
        ]
    },
    {
        "id": 124,
        "type": "reading",
        "level": "exam",
        "text": "A relational database transaction checkpoint is a point in time where the DBMS writes all dirty, in-memory pages to the physical storage disk, ensuring durability even if a sudden power crash occurs.",
        "question": "What is the primary function of a database transaction checkpoint?",
        "options": [
            "To check if helpdesk tickets are logged accurately.",
            "To write dirty, in-memory pages to physical disk storage, ensuring durability.",
            "To duplicate the indexing keys across read-only replicas.",
            "To encrypt BGP route advertisements on network routers."
        ],
        "correctAnswer": 1,
        "explanation": "El punto de control (checkpoint) sincroniza las transacciones de la memoria (páginas sucias) al disco de almacenamiento permanente para garantizar la persistencia física.",
        "translation": "Un punto de control (checkpoint) de transacción en bases de datos relacionales es un momento en el que el DBMS escribe todas las páginas sucias de la memoria en el disco de almacenamiento físico, lo que garantiza la durabilidad incluso si se produce una caída repentina de energía.",
        "vocabulary": [
            {"word": "checkpoint", "translation": "punto de control (checkpoint)"},
            {"word": "dirty pages", "translation": "páginas sucias (modificadas en memoria pero no guardadas)"},
            {"word": "power crash", "translation": "caída / corte de energía"}
        ]
    },
    {
        "id": 125,
        "type": "reading",
        "level": "exam",
        "text": "The ITIL service design phase defines the key availability metrics. Availability calculations must incorporate MTBF (Mean Time Between Failures) and MTTR (Mean Time to Repair) to evaluate operational health.",
        "question": "Which two metrics evaluate operational health in ITIL availability design?",
        "options": [
            "RTO and RPO.",
            "MTBF (Mean Time Between Failures) and MTTR (Mean Time to Repair).",
            "DNSSEC and BGP.",
            "Qualified and qualified digital certificates."
        ],
        "correctAnswer": 1,
        "explanation": "Las métricas operativas de disponibilidad de ITIL son el MTBF (tiempo medio entre fallos) y el MTTR (tiempo medio de reparación).",
        "translation": "La fase de diseño de servicios ITIL define las métricas de disponibilidad clave. Los cálculos de disponibilidad deben incorporar el MTBF (tiempo medio entre fallos) y el MTTR (tiempo medio de reparación) para evaluar la salud operativa.",
        "vocabulary": [
            {"word": "service design", "translation": "diseño del servicio"},
            {"word": "MTBF", "translation": "Tiempo medio entre fallos"},
            {"word": "MTTR", "translation": "Tiempo medio de reparación"}
        ]
    },
    {
        "id": 126,
        "type": "reading",
        "level": "exam",
        "text": "A hybrid cloud architecture combines on-premises private datacenter servers with public cloud instances. It allows administrations to host sensitive citizen records on-premises while using clouds for public scaling.",
        "question": "What is a secure application of a hybrid cloud architecture for public administrations?",
        "options": [
            "Outsourcing all data protection officer roles to foreign cloud vendors.",
            "Hosting sensitive records on-premises while leveraging public clouds for scaling public services.",
            "Deleting incremental backups to save cloud storage space.",
            "Disabling qualified electronic signatures in administrative resolutions."
        ],
        "correctAnswer": 1,
        "explanation": "La nube híbrida permite beneficiarse de la elasticidad de la nube pública para portales externos manteniendo datos altamente sensibles protegidos localmente (on-premises).",
        "translation": "Una arquitectura de nube híbrida combina servidores de centros de datos privados locales (on-premises) con instancias de nube pública. Permite a las administraciones alojar registros confidenciales de los ciudadanos en sus instalaciones, mientras utilizan la nube para escalar los servicios públicos.",
        "vocabulary": [
            {"word": "hybrid cloud", "translation": "nube híbrida"},
            {"word": "on-premises", "translation": "local / en las propias instalaciones"},
            {"word": "leveraging", "translation": "aprovechar / sacar partido de"}
        ]
    },
    {
        "id": 127,
        "type": "reading",
        "level": "exam",
        "text": "Under the ENS guidelines, security incident classification utilizes impact assessment. Any incident causing total interruption of critical administrative procedures for more than 4 hours is categorized as Very High.",
        "question": "What ENS classification is assigned to an incident interrupting critical procedures for over 4 hours?",
        "options": [
            "Low impact.",
            "Medium impact.",
            "Very High impact.",
            "No classification is assigned."
        ],
        "correctAnswer": 2,
        "explanation": "Las incidencias que suponen caídas prolongadas de servicios críticos de la administración pública se catalogan como Muy Altas en la gestión de incidentes del ENS.",
        "translation": "Según las directrices del ENS, la clasificación de los incidentes de seguridad utiliza la evaluación de impacto. Cualquier incidente que cause la interrupción total de los procedimientos administrativos críticos durante más de 4 horas se clasifica como Muy Alto.",
        "vocabulary": [
            {"word": "incident classification", "translation": "clasificación de incidentes"},
            {"word": "total interruption", "translation": "interrupción total"},
            {"word": "Very High", "translation": "Muy Alto"}
        ]
    },
    {
        "id": 128,
        "type": "reading",
        "level": "exam",
        "text": "The Spanish Ley 39/2015 dictates that if an interested party is not mandatory-bound to relate electronically, they can change their preference from physical to electronic communication (or vice versa) at any time.",
        "question": "When can a citizen not-bound to electronic relation change their communication preference under Ley 39/2015?",
        "options": [
            "Only at the beginning of the administrative procedure.",
            "At any time during the procedure.",
            "Only after receiving a physical notification resolution.",
            "They are never allowed to change it once selected."
        ],
        "correctAnswer": 1,
        "explanation": "Las personas físicas no obligadas a relacionarse por medios electrónicos pueden elegir y modificar en cualquier momento el medio de comunicación preferido.",
        "translation": "La Ley española 39/2015 dicta que si un interesado no está obligado a relacionarse electrónicamente, puede cambiar su preferencia de comunicación física a electrónica (o viceversa) en cualquier momento.",
        "vocabulary": [
            {"word": "mandatory-bound", "translation": "obligado / de adscripción obligatoria"},
            {"word": "interested party", "translation": "interesado / parte interesada"},
            {"word": "at any time", "translation": "en cualquier momento"}
        ]
    },
    {
        "id": 129,
        "type": "reading",
        "level": "exam",
        "text": "An administrative security operation center (SOC) continuously monitors the network security posture. The SOC analyzes logs from firewalls, routers, and host servers using Security Information and Event Management (SIEM) systems.",
        "question": "What system is utilized by a Security Operation Center (SOC) to analyze aggregated log files?",
        "options": [
            "A structured SQL index optimizer.",
            "A SIEM (Security Information and Event Management) system.",
            "An incremental backup scheduling software.",
            "An accessibility WCAG auditing script."
        ],
        "correctAnswer": 1,
        "explanation": "El SIEM centraliza, correlaciona y analiza la información de eventos y logs agregados que vigilan los analistas del SOC.",
        "translation": "Un centro de operaciones de seguridad administrativa (SOC) supervisa continuamente el estado de la seguridad de la red. El SOC analiza los registros de los cortafuegos, enrutadores y servidores host mediante sistemas de Gestión de Información y Eventos de Seguridad (SIEM).",
        "vocabulary": [
            {"word": "Security Operation Center", "translation": "Centro de Operaciones de Seguridad (SOC)"},
            {"word": "SIEM", "translation": "Gestión de Información y Eventos de Seguridad"},
            {"word": "aggregated logs", "translation": "registros agregados / consolidados"}
        ]
    },
    {
        "id": 130,
        "type": "reading",
        "level": "exam",
        "text": "The recovery point objective (RPO) and recovery time objective (RTO) are used to design the database backup schedule. Systems requiring near-zero RPO mandate continuous, synchronous active-active database clustering.",
        "question": "What database infrastructure is mandatory for systems requiring a near-zero Recovery Point Objective (RPO)?",
        "options": [
            "Weekly incremental backup scripts on tape drives.",
            "Continuous, synchronous active-active database clustering.",
            "A simple local relational database without indexes.",
            "An offsite cold backup storage center."
        ],
        "correctAnswer": 1,
        "explanation": "Si el RPO tolerado es cercano a cero (pérdida nula de transacciones), se requiere replicación síncrona en clúster activo-activo.",
        "translation": "El objetivo de punto de recuperación (RPO) y el objetivo de tiempo de recuperación (RTO) se utilizan para diseñar el programa de copias de seguridad de la base de datos. Los sistemas que requieren un RPO cercano a cero exigen un clúster de base de datos activo-activo síncrono y continuo.",
        "vocabulary": [
            {"word": "near-zero RPO", "translation": "RPO cercano a cero"},
            {"word": "synchronous clustering", "translation": "agrupación / replicación síncrona"},
            {"word": "backup schedule", "translation": "plan / calendario de copias de seguridad"}
        ]
    }
]

# EASY LISTENING (131-140)
easy_listening = [
    {
        "id": 131,
        "type": "listening",
        "level": "easy",
        "text": "A database query is a structured request to retrieve information from database tables. Relational systems utilize SQL queries, while NoSQL systems use custom API endpoints.",
        "question": "What is the primary purpose of a database query?",
        "options": [
            "To back up the network router configuration.",
            "To retrieve information from database tables.",
            "To physical replace server processors.",
            "To check the server cooling temperature."
        ],
        "correctAnswer": 1,
        "explanation": "Una consulta de base de datos es una solicitud estructurada para recuperar información de las tablas.",
        "translation": "Una consulta de base de datos es una solicitud estructurada para recuperar información de las tablas de la base de datos. Los sistemas relacionales utilizan consultas SQL, mientras que los sistemas NoSQL utilizan extremos de API personalizados.",
        "vocabulary": [
            {"word": "query", "translation": "consulta"},
            {"word": "retrieve", "translation": "recuperar / extraer"},
            {"word": "utilize", "translation": "utilizar / emplear"}
        ]
    },
    {
        "id": 132,
        "type": "listening",
        "level": "easy",
        "text": "Cloud storage allows organizations to store files and folders in secure online buckets. This eliminates the need for maintaining expensive physical NAS drives in on-premises datacenters.",
        "question": "What physical hardware is eliminated by adopting cloud storage buckets?",
        "options": [
            "Network security firewalls.",
            "Expensive physical NAS drives.",
            "Biometric room scanners.",
            "Fiber connection routers."
        ],
        "correctAnswer": 1,
        "explanation": "El almacenamiento en la nube sustituye a los dispositivos físicos NAS (Network Attached Storage) locales.",
        "translation": "El almacenamiento en la nube permite a las organizaciones almacenar archivos y carpetas en contenedores (buckets) seguros en línea. Esto elimina la necesidad de mantener costosas unidades físicas NAS en los centros de datos locales.",
        "vocabulary": [
            {"word": "buckets", "translation": "contenedores / depósitos"},
            {"word": "NAS drives", "translation": "unidades de almacenamiento en red (NAS)"},
            {"word": "eliminates", "translation": "elimina / evita"}
        ]
    },
    {
        "id": 133,
        "type": "listening",
        "level": "easy",
        "text": "Antivirus scanning analyzes files for known signatures of malicious software. Daily updates ensure the system remains resilient against emerging security vulnerabilities.",
        "question": "What does antivirus scanning utilize to detect malicious software?",
        "options": [
            "SQL index optimization keys.",
            "Known signatures of malicious software.",
            "Physical access proximity cards.",
            "BGP routing route advertisements."
        ],
        "correctAnswer": 1,
        "explanation": "Los escaneos antivirus detectan software malicioso buscando firmas o patrones conocidos de código dañino.",
        "translation": "El escaneo de antivirus analiza los archivos en busca de firmas conocidas de software malicioso. Las actualizaciones diarias garantizan que el sistema siga siendo resistente frente a las nuevas vulnerabilidades de seguridad.",
        "vocabulary": [
            {"word": "scanning", "translation": "análisis / escaneo"},
            {"word": "signatures", "translation": "firmas / patrones"},
            {"word": "resilient", "translation": "resistente / resiliente"}
        ]
    },
    {
        "id": 134,
        "type": "listening",
        "level": "easy",
        "text": "The IT helpdesk records every incident in a central log file. This ticketing practice helps track unresolved issues and guarantees that users receive technical assistance.",
        "question": "What is recorded by the IT helpdesk in a central log file?",
        "options": [
            "Every technical incident reported.",
            "The physical temperature of server processors.",
            "Digital certificates of citizens.",
            "Symmetric database replication keys."
        ],
        "correctAnswer": 0,
        "explanation": "El helpdesk registra cada incidencia técnica en un archivo de log o sistema de tickets centralizado.",
        "translation": "El soporte técnico de TI (helpdesk) registra cada incidencia en un archivo de registro central. Esta práctica de tickets ayuda a realizar un seguimiento de los problemas no resueltos y garantiza que los usuarios reciban asistencia técnica.",
        "vocabulary": [
            {"word": "log file", "translation": "archivo de registro / log"},
            {"word": "ticketing", "translation": "emisión / gestión de tickets"},
            {"word": "unresolved", "translation": "no resuelto / pendiente"}
        ]
    },
    {
        "id": 135,
        "type": "listening",
        "level": "easy",
        "text": "An organization should establish a backup schedule consisting of daily incremental copies and weekly full backups. This ensures a balanced protection of system state.",
        "question": "What backup schedule is recommended for balanced state protection?",
        "options": [
            "Monthly manual backups exclusively.",
            "Daily incremental copies and weekly full backups.",
            "Hourly physical tape drive replacements.",
            "No schedule, backups should be completely random."
        ],
        "correctAnswer": 1,
        "explanation": "Un plan de copia recomendado combina copias incrementales diarias con copias completas semanales.",
        "translation": "Una organización debe establecer un programa de copias de seguridad que conste de copias incrementales diarias y copias de seguridad completas semanales. Esto garantiza una protección equilibrada del estado del sistema.",
        "vocabulary": [
            {"word": "backup schedule", "translation": "plan / calendario de copias de seguridad"},
            {"word": "daily", "translation": "diario"},
            {"word": "weekly", "translation": "semanal"}
        ]
    },
    {
        "id": 136,
        "type": "listening",
        "level": "easy",
        "text": "Network switches connect multiple devices within a single local subnetwork. Routers, on the other hand, are required to direct data packets between separate computer networks.",
        "question": "What is the primary function of a network switch within a subnetwork?",
        "options": [
            "To connect separate networks globally.",
            "To connect multiple devices within a single local subnetwork.",
            "To host relational SQL database tables.",
            "To encrypt data at rest on servers."
        ],
        "correctAnswer": 1,
        "explanation": "El conmutador (switch) conecta dispositivos dentro de la misma subred, mientras que el router comunica subredes distintas.",
        "translation": "Los conmutadores (switches) de red conectan múltiples dispositivos dentro de una única subred local. Los enrutadores (routers), por otro lado, son necesarios para dirigir paquetes de datos entre redes informáticas distintas.",
        "vocabulary": [
            {"word": "network switch", "translation": "conmutador de red / switch"},
            {"word": "devices", "translation": "dispositivos"},
            {"word": "on the other hand", "translation": "por otro lado / por el contrario"}
        ]
    },
    {
        "id": 137,
        "type": "listening",
        "level": "easy",
        "text": "Under Spanish public regulations, citizen notifications can be received electronically. Citizens receive an email alerting them to log into the Electronic Office to read resolutions.",
        "question": "How are citizens alerted about new electronic administrative notifications?",
        "options": [
            "Via physical post office mail.",
            "Through an email alert directing them to log into the Electronic Office.",
            "By a voice call from a database administrator.",
            "Through a public announcement on the radio."
        ],
        "correctAnswer": 1,
        "explanation": "Se avisa al ciudadano mediante correo electrónico de que tiene una notificación electrónica disponible en la Sede Electrónica.",
        "translation": "Según la normativa pública española, las notificaciones a los ciudadanos pueden recibirse por vía electrónica. Los ciudadanos reciben un correo electrónico que les avisa de que deben iniciar sesión en la Sede Electrónica para leer las resoluciones.",
        "vocabulary": [
            {"word": "notifications", "translation": "notificaciones"},
            {"word": "log into", "translation": "iniciar sesión en"},
            {"word": "Electronic Office", "translation": "Sede Electrónica"}
        ]
    },
    {
        "id": 138,
        "type": "listening",
        "level": "easy",
        "text": "In database administration, tables consist of columns and rows. Each row must be uniquely identified by a primary key column to ensure data uniqueness and integrity.",
        "question": "What database column ensures row uniqueness and data integrity?",
        "options": [
            "An index cache memory.",
            "A primary key column.",
            "A dynamic routing index.",
            "An OAuth token."
        ],
        "correctAnswer": 1,
        "explanation": "La clave primaria (primary key) garantiza la unicidad e integridad de cada fila (registro) en una tabla.",
        "translation": "En la administración de bases de datos, las tablas constan de columnas y filas. Cada fila debe estar identificada de forma única por una columna de clave primaria para garantizar la unicidad e integridad de los datos.",
        "vocabulary": [
            {"word": "primary key", "translation": "clave primaria"},
            {"word": "uniquely identified", "translation": "identificado de forma única"},
            {"word": "rows", "translation": "filas / registros"}
        ]
    },
    {
        "id": 139,
        "type": "listening",
        "level": "easy",
        "text": "Malware is a general term describing malicious software designed to disrupt, damage, or gain unauthorized access to computer systems and administrative networks.",
        "question": "What is the common purpose of malware software?",
        "options": [
            "To optimize SQL database queries.",
            "To disrupt, damage, or gain unauthorized access to systems.",
            "To schedule daily incremental backups.",
            "To route data packets between subnets."
        ],
        "correctAnswer": 1,
        "explanation": "El malware tiene como objetivo dañar, alterar o conseguir acceso no autorizado a los sistemas informáticos.",
        "translation": "Malware es un término general que describe el software malicioso diseñado para alterar, dañar u obtener acceso no autorizado a sistemas informáticos y redes administrativas.",
        "vocabulary": [
            {"word": "malware", "translation": "software malicioso / malware"},
            {"word": "disrupt", "translation": "alterar / interrumpir"},
            {"word": "damage", "translation": "dañar / perjudicar"}
        ]
    },
    {
        "id": 140,
        "type": "listening",
        "level": "easy",
        "text": "A network firewall uses a set of security rules to filter incoming connections. It permits safe traffic while blocking unauthorized ports like Telnet or unencrypted FTP.",
        "question": "Which port would typically be blocked by a secure network firewall?",
        "options": [
            "Only secure HTTPS connections.",
            "Unauthorized ports like Telnet or unencrypted FTP.",
            "Local backup tape drives.",
            "Relational database index updates."
        ],
        "correctAnswer": 1,
        "explanation": "Un cortafuegos bloquea puertos y protocolos inseguros o no autorizados, como Telnet o FTP sin cifrar.",
        "translation": "Un cortafuegos de red utiliza un conjunto de reglas de seguridad para filtrar las conexiones entrantes. Permite el tráfico seguro a la vez que bloquea puertos no autorizados como Telnet o FTP sin cifrar.",
        "vocabulary": [
            {"word": "rules", "translation": "reglas / directivas"},
            {"word": "unencrypted", "translation": "sin cifrar"},
            {"word": "incoming", "translation": "entrante"}
        ]
    }
]

# MEDIUM LISTENING (141-170)
medium_listening = [
    {
        "id": 141,
        "type": "listening",
        "level": "medium",
        "text": "High availability server clustering groups multiple physical nodes together. If one server experiences hardware failure, active cluster nodes automatically take over operations to minimize downtime.",
        "question": "What occurs when one physical node in a high-availability cluster fails?",
        "options": [
            "All database tables are deleted immediately.",
            "Active cluster nodes automatically take over operations to minimize downtime.",
            "The network switch replaces the router dynamically.",
            "Helpdesk tickets are routed to external citizens."
        ],
        "correctAnswer": 1,
        "explanation": "En un clúster de alta disponibilidad, si un nodo falla, los restantes asumen el control para mantener el servicio activo.",
        "translation": "La agrupación de servidores de alta disponibilidad (clustering) agrupa varios nodos físicos. Si un servidor experimenta un fallo de hardware, los nodos activos del clúster se hacen cargo automáticamente de las operaciones para minimizar el tiempo de inactividad.",
        "vocabulary": [
            {"word": "clustering", "translation": "agrupación en clúster / clúster"},
            {"word": "failure", "translation": "fallo / avería"},
            {"word": "downtime", "translation": "tiempo de inactividad / parada de servicio"}
        ]
    },
    {
        "id": 142,
        "type": "listening",
        "level": "medium",
        "text": "A differential backup saves all data that has changed since the last full backup. Unlike incremental backups, restoring from a differential backup only requires the full backup and the latest differential copy.",
        "question": "What is required to restore data using a differential backup strategy?",
        "options": [
            "Every daily incremental copy since the start of the year.",
            "The full backup and the latest differential copy.",
            "A clean operating system installation tape.",
            "Symmetric AES-256 keys exclusively."
        ],
        "correctAnswer": 1,
        "explanation": "La restauración diferencial solo requiere la última copia de seguridad completa y la última copia diferencial.",
        "translation": "Una copia de seguridad diferencial guarda todos los datos que han cambiado desde la última copia de seguridad completa. A diferencia de las copias de seguridad incrementales, la restauración a partir de una copia diferencial sólo requiere la copia completa y la última copia diferencial.",
        "vocabulary": [
            {"word": "differential backup", "translation": "copia de seguridad diferencial"},
            {"word": "restoring", "translation": "restaurar / recuperar"},
            {"word": "latest", "translation": "último / más reciente"}
        ]
    },
    {
        "id": 143,
        "type": "listening",
        "level": "medium",
        "text": "Hypervisors virtualize physical servers into independent logical instances. Type 1 hypervisors run directly on bare metal hardware, providing maximum efficiency for administrative host workloads.",
        "question": "Where does a Type 1 hypervisor run in server infrastructure?",
        "options": [
            "On top of an existing commercial operating system.",
            "Directly on the physical bare metal hardware.",
            "Within a cloud web browser container.",
            "Inside the relational database index layer."
        ],
        "correctAnswer": 1,
        "explanation": "Los hipervisores de Tipo 1 (bare metal) se ejecutan directamente sobre el hardware físico, ofreciendo un alto rendimiento.",
        "translation": "Los hipervisores virtualizan los servidores físicos en instancias lógicas independientes. Los hipervisores de tipo 1 se ejecutan directamente en el hardware físico (bare metal), lo que proporciona la máxima eficiencia para las cargas de trabajo de los hosts administrativos.",
        "vocabulary": [
            {"word": "bare metal", "translation": "metal desnudo / hardware físico directo"},
            {"word": "Type 1 hypervisor", "translation": "hipervisor de tipo 1"},
            {"word": "efficiency", "translation": "eficiencia / rendimiento"}
        ]
    },
    {
        "id": 144,
        "type": "listening",
        "level": "medium",
        "text": "The ENS Medium profile mandates formal security incident procedures. Organizations must classify, document, and report significant incidents directly to CCN-CERT to improve cyber response coordination.",
        "question": "Which national entity must receive significant security incident reports under ENS Medium profile?",
        "options": [
            "The local helpdesk queue manager.",
            "CCN-CERT.",
            "An external cloud host provider.",
            "The database software compiler."
        ],
        "correctAnswer": 1,
        "explanation": "El Esquema Nacional de Seguridad exige reportar los incidentes de seguridad significativos al organismo nacional de respuesta (CCN-CERT).",
        "translation": "El perfil Medio del ENS obliga a disponer de procedimientos formales para incidentes de seguridad. Las organizaciones deben clasificar, documentar e informar de los incidentes significativos directamente al CCN-CERT para mejorar la coordinación de la ciberrespuesta.",
        "vocabulary": [
            {"word": "mandates", "translation": "obliga / prescribe"},
            {"word": "significant", "translation": "significativo / relevante"},
            {"word": "report", "translation": "informar / reportar"}
        ]
    },
    {
        "id": 145,
        "type": "listening",
        "level": "medium",
        "text": "Spanish Ley 39/2015 establishes electronic administrative registries. Documents submitted in paper form by citizens must be digitized immediately at the office registry to enter the workflow.",
        "question": "What must be done immediately with paper documents submitted by citizens under Ley 39/2015?",
        "options": [
            "They must be physically sent to a remote cold site warehouse.",
            "They must be digitized immediately at the office registry.",
            "They must be stored in server room racks without scanning.",
            "They must be destroyed without creating digital copies."
        ],
        "correctAnswer": 1,
        "explanation": "La ley exige digitalizar de inmediato las solicitudes en papel presentadas por los ciudadanos para incorporarlas al expediente electrónico.",
        "translation": "La Ley española 39/2015 establece los registros administrativos electrónicos. Los documentos presentados en papel por los ciudadanos deben digitalizarse inmediatamente en la oficina de registro para entrar en el flujo de trabajo.",
        "vocabulary": [
            {"word": "digitized", "translation": "digitalizado"},
            {"word": "registries", "translation": "registros"},
            {"word": "immediately", "translation": "inmediatamente"}
        ]
    },
    {
        "id": 146,
        "type": "listening",
        "level": "medium",
        "text": "Under ITIL guidelines, Service Level Agreements (SLAs) define resolution targets. Helpdesk software tracks ticket lifetimes against these targets, generating warnings before breaches occur.",
        "question": "What metric is tracked by helpdesk software against Service Level Agreements (SLAs)?",
        "options": [
            "Server room physical temperature.",
            "Ticket lifetime compared to resolution targets.",
            "The strength of DNSSEC signatures.",
            "Database column indexes count."
        ],
        "correctAnswer": 1,
        "explanation": "El software de soporte mide el ciclo de vida del ticket frente a los tiempos límite del SLA para alertar antes de que se venzan.",
        "translation": "Según las directrices de ITIL, los acuerdos de nivel de servicio (SLA) definen los objetivos de resolución. El software de soporte (helpdesk) realiza un seguimiento de la vida útil de los tickets con respecto a estos objetivos, generando advertencias antes de que se produzcan incumplimientos.",
        "vocabulary": [
            {"word": "Service Level Agreements", "translation": "acuerdos de nivel de servicio (SLAs)"},
            {"word": "resolution targets", "translation": "objetivos de resolución"},
            {"word": "breaches", "translation": "incumplimientos / violaciones (del plazo)"}
        ]
    },
    {
        "id": 147,
        "type": "listening",
        "level": "medium",
        "text": "Database indexing using B-Tree structures speeds up SELECT operations by sorting columns logically. However, indexes slow down INSERT and UPDATE operations because the DBMS must rebuild B-Tree nodes.",
        "question": "What is a negative side effect of adding multiple indexes to a database table?",
        "options": [
            "It slows down SELECT operations.",
            "It slows down INSERT and UPDATE operations.",
            "It encrypts the tables with asymmetric keys.",
            "It deletes physical backup files automatically."
        ],
        "correctAnswer": 1,
        "explanation": "Los índices aceleran las consultas SELECT pero ralentizan las escrituras (INSERT/UPDATE) porque obligan a recalcular el índice.",
        "translation": "La indexación de bases de datos mediante estructuras B-Tree activa o acelera las operaciones SELECT al ordenar lógicamente las columnas. Sin embargo, los índices ralentizan las operaciones INSERT y UPDATE porque el DBMS debe reconstruir los nodos B-Tree.",
        "vocabulary": [
            {"word": "indexing", "translation": "indexación"},
            {"word": "B-Tree structures", "translation": "estructuras de árbol B (B-Tree)"},
            {"word": "side effect", "translation": "efecto secundario"}
        ]
    },
    {
        "id": 148,
        "type": "listening",
        "level": "medium",
        "text": "A Data Protection Officer (DPO) in the public sector monitors compliance with data protection laws. The DPO acts as the primary contact point for citizens exercising their digital rights.",
        "question": "Who acts as the primary contact point for citizens exercising digital data rights in public entities?",
        "options": [
            "A helpdesk support technician.",
            "The Data Protection Officer (DPO).",
            "An external cloud host provider.",
            "A database backup administrator."
        ],
        "correctAnswer": 1,
        "explanation": "El Delegado de Protección de Datos (DPO) atiende las consultas y reclamaciones de los ciudadanos sobre sus datos personales.",
        "translation": "Un Delegado de Protección de Datos (DPO) en el sector público supervisa el cumplimiento de las leyes de protección de datos. El DPO actúa como punto de contacto principal para los ciudadanos que ejercen sus derechos digitales.",
        "vocabulary": [
            {"word": "Data Protection Officer", "translation": "Delegado de Protección de Datos (DPO)"},
            {"word": "compliance", "translation": "cumplimiento / observancia"},
            {"word": "exercising", "translation": "ejercer (derechos)"}
        ]
    },
    {
        "id": 149,
        "type": "listening",
        "level": "medium",
        "text": "Virtual Local Area Networks (VLANs) segment network traffic at the data link layer. This segregation blocks different subnets from communicating directly unless routed by a secure firewall.",
        "question": "At which OSI layer do Virtual Local Area Networks (VLANs) segment network traffic?",
        "options": [
            "The physical layer.",
            "The data link layer.",
            "The application layer.",
            "The transport layer."
        ],
        "correctAnswer": 1,
        "explanation": "Las VLANs segmentan las redes de área local a nivel de la capa 2 del modelo OSI (capa de enlace de datos / data link layer).",
        "translation": "Las redes de área local virtuales (VLAN) segmentan el tráfico de red en la capa de enlace de datos. Esta segregación impide que diferentes subredes se comuniquen directamente a menos que sean enrutadas por un cortafuegos seguro.",
        "vocabulary": [
            {"word": "Virtual Local Area Networks", "translation": "redes de área local virtuales (VLANs)"},
            {"word": "data link layer", "translation": "capa de enlace de datos"},
            {"word": "segment", "translation": "segmentar / dividir"}
        ]
    },
    {
        "id": 150,
        "type": "listening",
        "level": "medium",
        "text": "Deploying Virtual Desktop Infrastructure (VDI) reduces the maintenance costs of local workstations. Public servants use lightweight thin clients to connect securely to remote server environments.",
        "question": "What terminal devices do public servants use to connect to remote VDI environments?",
        "options": [
            "Symmetric database servers.",
            "Thin clients.",
            "Physical tape backups.",
            "Local hypervisor servers."
        ],
        "correctAnswer": 1,
        "explanation": "Los terminales ligeros (thin clients) se utilizan en entornos VDI para conectarse a escritorios virtuales alojados centralmente.",
        "translation": "La implantación de la infraestructura de escritorios virtuales (VDI) reduce los costes de mantenimiento de los puestos de trabajo locales. Los empleados públicos utilizan clientes ligeros (thin clients) para conectarse de forma segura a entornos de servidores remotos.",
        "vocabulary": [
            {"word": "thin clients", "translation": "clientes ligeros (thin clients)"},
            {"word": "lightweight", "translation": "ligero / de bajo consumo"},
            {"word": "deploying", "translation": "desplegar / implantar"}
        ]
    },
    {
        "id": 151,
        "type": "listening",
        "level": "medium",
        "text": "A disaster recovery plan RTO of twelve hours requires that all critical applications be restored and running within twelve hours after a major infrastructure failure.",
        "question": "What does a Recovery Time Objective (RTO) of twelve hours represent?",
        "options": [
            "Symmetric backups must be run twelve times a day.",
            "Critical applications must be restored and running within twelve hours of a failure.",
            "Relational database tables must be restricted to twelve index keys.",
            "DNSSEC public keys must be changed every twelve hours."
        ],
        "correctAnswer": 1,
        "explanation": "Un RTO de 12 horas fija el límite máximo de tiempo para restablecer el servicio a los usuarios tras un incidente.",
        "translation": "Un RTO del plan de recuperación ante desastres de doce horas exige que todas las aplicaciones críticas estén restauradas y en funcionamiento en un plazo de doce horas tras un fallo grave de la infraestructura.",
        "vocabulary": [
            {"word": "restored", "translation": "restaurado / recuperado"},
            {"word": "failure", "translation": "fallo / avería"},
            {"word": "RTO", "translation": "Tiempo objetivo de recuperación"}
        ]
    },
    {
        "id": 152,
        "type": "listening",
        "level": "medium",
        "text": "Ley 40/2015 establishes that public sectors must collaborate electronically. Shared directories and interoperable platforms prevent departments from purchasing redundant systems, reducing public spending.",
        "question": "According to Ley 40/2015, what is the main benefit of shared directories and interoperable platforms?",
        "options": [
            "They double the speed of local network interfaces.",
            "They prevent departments from purchasing redundant systems, reducing spending.",
            "They eliminate the requirement for qualified digital signatures.",
            "They host NoSQL database servers exclusively."
        ],
        "correctAnswer": 1,
        "explanation": "El uso compartido de infraestructuras y directorios interoperables evita compras duplicadas e ineficiencias en el gasto público.",
        "translation": "La Ley 40/2015 establece que los sectores públicos deben colaborar electrónicamente. Los directorios compartidos y las plataformas interoperables evitan que los departamentos compren sistemas redundantes, reduciendo el gasto público.",
        "vocabulary": [
            {"word": "collaborate", "translation": "colaborar"},
            {"word": "spending", "translation": "gasto / desembolso"},
            {"word": "shared directories", "translation": "directorios compartidos"}
        ]
    },
    {
        "id": 153,
        "type": "listening",
        "level": "medium",
        "text": "Secure email communications in public administration utilize S/MIME or PGP encryption. These protocols guarantee both confidentiality of the email content and non-repudiation of the sender.",
        "question": "Which security properties are guaranteed by utilizing S/MIME in administrative emails?",
        "options": [
            "Symmetric database replication speeds.",
            "Confidentiality and non-repudiation.",
            "VPC network isolation boundaries.",
            "Automatic helpdesk ticketing resolution."
        ],
        "correctAnswer": 1,
        "explanation": "S/MIME proporciona cifrado (confidencialidad) y firma digital (autenticidad y no repudio) para el correo electrónico.",
        "translation": "Las comunicaciones de correo electrónico seguras en la administración pública utilizan el cifrado S/MIME o PGP. Estos protocolos garantizan tanto la confidencialidad del contenido del correo electrónico como el no repudio del remitente.",
        "vocabulary": [
            {"word": "non-repudiation", "translation": "no repudio / imposibilidad de denegación"},
            {"word": "sender", "translation": "remitente / emisor"},
            {"word": "confidentiality", "translation": "confidencialidad"}
        ]
    },
    {
        "id": 154,
        "type": "listening",
        "level": "medium",
        "text": "A foreign key in a database table establishes a relationship with a primary key in another table. The DBMS enforces referential integrity to prevent users from deleting active parent records.",
        "question": "What does referential integrity prevent in relational database administration?",
        "options": [
            "Adding primary keys to relational schemas.",
            "Deleting active parent records that have related child rows.",
            "Configuring firewall security rules.",
            "Scheduling weekly incremental backups."
        ],
        "correctAnswer": 1,
        "explanation": "La integridad referencial impide borrar registros padre cuyos identificadores están vinculados a filas de tablas hijo (foreign keys).",
        "translation": "Una clave ajena (foreign key) en una tabla de base de datos establece una relación con una clave primaria en otra tabla. El DBMS impone la integridad referencial para evitar que los usuarios eliminen registros padre activos.",
        "vocabulary": [
            {"word": "foreign key", "translation": "clave ajena / foránea"},
            {"word": "referential integrity", "translation": "integridad referencial"},
            {"word": "parent records", "translation": "registros padre / principales"}
        ]
    },
    {
        "id": 155,
        "type": "listening",
        "level": "medium",
        "text": "Network subnetting uses CIDR (Classless Inter-Domain Routing) notation. A subnet marked as /24 provides 256 physical IP addresses, of which 254 are assignable to network hosts.",
        "question": "How many assignable host IP addresses does a /24 subnet mask provide?",
        "options": [
            "256 addresses.",
            "254 addresses.",
            "128 addresses.",
            "1024 addresses."
        ],
        "correctAnswer": 1,
        "explanation": "En una subred /24, hay 256 IPs. Dos se reservan (red y broadcast), dejando exactamente 254 utilizables para hosts.",
        "translation": "La división en subredes de red utiliza la notación CIDR (enrutamiento sin clases entre dominios). Una subred marcada como /24 proporciona 256 direcciones IP físicas, de las cuales 254 son asignables a hosts de red.",
        "vocabulary": [
            {"word": "subnetting", "translation": "creación de subredes / subnetting"},
            {"word": "CIDR notation", "translation": "notación CIDR"},
            {"word": "hosts", "translation": "equipos / hosts"}
        ]
    },
    {
        "id": 156,
        "type": "listening",
        "level": "medium",
        "text": "ITIL guidelines categorize incidents by priority based on urgency and impact. A critical hardware failure on the main database server is immediately given highest priority due to widespread impact.",
        "question": "What is the priority of a main database server failure under ITIL categorization?",
        "options": [
            "Low priority.",
            "Highest priority, due to high impact and urgency.",
            "Medium priority, resolved in weekly batches.",
            "No priority is assigned."
        ],
        "correctAnswer": 1,
        "explanation": "Las caídas de bases de datos críticas reciben prioridad máxima inmediata por su enorme impacto en el servicio público.",
        "translation": "Las directrices de ITIL clasifican las incidencias por prioridad en función de la urgencia y el impacto. Un fallo crítico de hardware en el servidor de base de datos principal recibe inmediatamente la prioridad más alta debido a su impacto generalizado.",
        "vocabulary": [
            {"word": "urgency", "translation": "urgencia"},
            {"word": "priority", "translation": "prioridad"},
            {"word": "widespread", "translation": "generalizado / masivo"}
        ]
    },
    {
        "id": 157,
        "type": "listening",
        "level": "medium",
        "text": "Cybersecurity password rotation policies are balanced by password history limits. This prevent public servants from reusing their previous ten passwords, forcing the creation of truly unique credentials.",
        "question": "What is the security purpose of maintaining a password history limit?",
        "options": [
            "To speed up the network interface login.",
            "To prevent users from reusing their previous passwords.",
            "To automatically encrypt the local email logs.",
            "To reduce the number of helpdesk support tickets."
        ],
        "correctAnswer": 1,
        "explanation": "El historial de contraseñas evita que los usuarios alternen o reutilicen contraseñas anteriores al verse obligados a cambiarlas.",
        "translation": "Las políticas de rotación de contraseñas de ciberseguridad se equilibran mediante límites en el historial de contraseñas. Esto evita que los empleados públicos reutilicen sus diez contraseñas anteriores, obligándoles a crear credenciales verdaderamente únicas.",
        "vocabulary": [
            {"word": "password rotation", "translation": "rotación de contraseñas"},
            {"word": "history limits", "translation": "límites de historial"},
            {"word": "reusing", "translation": "reutilizar"}
        ]
    },
    {
        "id": 158,
        "type": "listening",
        "level": "medium",
        "text": "Cloud environments allow horizontal autoscaling. This mechanism adds more virtual server instances dynamically during high network traffic load, and terminates them when the demand drops to reduce costs.",
        "question": "How does cloud horizontal autoscaling respond when network traffic drops?",
        "options": [
            "It deletes the master database tables.",
            "It terminates excess virtual server instances dynamically to reduce costs.",
            "It replaces virtual private networks with physical ones.",
            "It alerts the DPO to initiate a DPIA assessment."
        ],
        "correctAnswer": 1,
        "explanation": "El escalado horizontal dinámico (autoscaling) reduce instancias cuando baja la carga para no incurrir en costes innecesarios.",
        "translation": "Los entornos en la nube permiten el escalado automático horizontal (autoscaling). Este mecanismo añade más instancias de servidores virtuales de forma dinámica durante un tráfico de red elevado, y las finaliza cuando la demanda cae para reducir costes.",
        "vocabulary": [
            {"word": "horizontal autoscaling", "translation": "escalado automático horizontal"},
            {"word": "instances", "translation": "instancias"},
            {"word": "drops", "translation": "cae / disminuye"}
        ]
    },
    {
        "id": 159,
        "type": "listening",
        "level": "medium",
        "text": "The ENS defines the security dimension of integrity as guaranteeing that information is not modified by unauthorized users. Digital signatures are the primary control utilized to ensure this dimension.",
        "question": "Which security dimension of the ENS is guaranteed by utilizing digital signatures?",
        "options": [
            "Traceability.",
            "Integrity.",
            "Confidentiality.",
            "Bandwidth."
        ],
        "correctAnswer": 1,
        "explanation": "La integridad (integrity) garantiza que los datos no se modifiquen sin autorización, y la firma digital es clave para asegurar esto.",
        "translation": "El ENS define la dimensión de seguridad de la integridad como la garantía de que la información no sea modificada por usuarios no autorizados. Las firmas digitales son el principal control utilizado para garantizar esta dimensión.",
        "vocabulary": [
            {"word": "integrity", "translation": "integridad"},
            {"word": "modified", "translation": "modificado / alterado"},
            {"word": "control", "translation": "control / medida protectora"}
        ]
    },
    {
        "id": 160,
        "type": "listening",
        "level": "medium",
        "text": "Under Spanish Ley 39/2015, administrative timeframes are calculated in working days (días hábiles), which excludes Saturdays, Sundays, and public holidays, unless another law dictates calendar days.",
        "question": "What is excluded when calculating administrative timeframes in working days (días hábiles)?",
        "options": [
            "Only active working weekdays.",
            "Saturdays, Sundays, and public holidays.",
            "The time required to log helpdesk tickets.",
            "Incremental database backup schedules."
        ],
        "correctAnswer": 1,
        "explanation": "Los plazos señalados por días hábiles en Ley 39/2015 excluyen los sábados, los domingos y los días declarados festivos.",
        "translation": "Con arreglo a la Ley española 39/2015, los plazos administrativos se calculan en días hábiles, lo que excluye los sábados, los domingos y los días festivos, a menos que otra ley prescriba días naturales.",
        "vocabulary": [
            {"word": "timeframes", "translation": "plazos / límites de tiempo"},
            {"word": "working days", "translation": "días hábiles"},
            {"word": "holidays", "translation": "festivos"}
        ]
    },
    {
        "id": 161,
        "type": "listening",
        "level": "medium",
        "text": "Offsite backups are storage copies kept at a separate physical location or secure cloud repository. This geography protects data against local physical disasters like fires or datacenter floods.",
        "question": "What is the primary advantage of keeping offsite backups?",
        "options": [
            "They reduce local network card latency.",
            "They protect data against local physical disasters like fires or floods.",
            "They simplify the database query index optimization.",
            "They eliminate the need for Qualified electronic certificates."
        ],
        "correctAnswer": 1,
        "explanation": "Las copias fuera de las instalaciones (offsite) aíslan los datos de catástrofes físicas en el centro de datos principal.",
        "translation": "Las copias de seguridad externas (offsite) son copias de almacenamiento guardadas en una ubicación física independiente o en un repositorio seguro en la nube. Esta geografía protege los datos contra catástrofes físicas locales, como incendios o inundaciones en los centros de datos.",
        "vocabulary": [
            {"word": "offsite backups", "translation": "copias de seguridad externas / fuera del sitio"},
            {"word": "floods", "translation": "inundaciones"},
            {"word": "fires", "translation": "incendios"}
        ]
    },
    {
        "id": 162,
        "type": "listening",
        "level": "medium",
        "text": "SQL databases are preferred for transactional consistency, while NoSQL databases scale horizontally to store vast volumes of unstructured log files and system metrics dynamically.",
        "question": "What is a common application of NoSQL databases in administrative systems?",
        "options": [
            "Enforcing ACID transaction isolation exclusively.",
            "Storing vast volumes of unstructured log files and system metrics.",
            "Routing Border Gateway Protocol route advertisements.",
            "Generating qualified electronic certificates."
        ],
        "correctAnswer": 1,
        "explanation": "Las bases NoSQL son idóneas para almacenar volúmenes masivos de datos no estructurados o logs semiestructurados con escalabilidad horizontal.",
        "translation": "Las bases de datos SQL son preferibles para la consistencia transaccional, mientras que las bases de datos NoSQL se escalan horizontalmente para almacenar grandes volúmenes de archivos de registro (logs) no estructurados y métricas de sistemas de forma dinámica.",
        "vocabulary": [
            {"word": "unstructured", "translation": "no estructurado"},
            {"word": "log files", "translation": "archivos de registro / logs"},
            {"word": "vast volumes", "translation": "grandes / masivos volúmenes"}
        ]
    },
    {
        "id": 163,
        "type": "listening",
        "level": "medium",
        "text": "A cybersecurity vulnerability assessment scans servers to discover software security holes. This audit should be executed monthly to detect missing security patches and software flaws.",
        "question": "How often is a vulnerability assessment scan recommended for public administrative servers?",
        "options": [
            "Once every ten years.",
            "Monthly, to detect missing security patches and flaws.",
            "Only after a massive data breach occurs.",
            "Every ninety minutes."
        ],
        "correctAnswer": 1,
        "explanation": "Los escaneos de vulnerabilidades periódicos (mensuales) permiten corregir fallos y aplicar parches de seguridad antes de que se exploten.",
        "translation": "Una evaluación de vulnerabilidades de ciberseguridad analiza los servidores para descubrir fallos de seguridad de software. Esta auditoría debe ejecutarse mensualmente para detectar parches de seguridad faltantes y fallos de software.",
        "vocabulary": [
            {"word": "vulnerability", "translation": "vulnerabilidad"},
            {"word": "scans", "translation": "analiza / escanea"},
            {"word": "patches", "translation": "parches de seguridad"}
        ]
    },
    {
        "id": 164,
        "type": "listening",
        "level": "medium",
        "text": "Network bandwidth monitoring is performed using Simple Network Management Protocol (SNMP). SNMP collects traffic statistics from routers and switches, alert administrators during network congestion.",
        "question": "Which protocol is utilized to collect traffic statistics from routers and switches?",
        "options": [
            "OAuth 2.0.",
            "SNMP (Simple Network Management Protocol).",
            "DNSSEC.",
            "VRRP."
        ],
        "correctAnswer": 1,
        "explanation": "El protocolo SNMP se usa habitualmente para la supervisión y gestión de dispositivos de red como routers y switches.",
        "translation": "La supervisión del ancho de banda de la red se realiza mediante el Protocolo Simple de Gestión de Red (SNMP). SNMP recopila estadísticas de tráfico de enrutadores y conmutadores, alertando a los administradores durante la congestión de la red.",
        "vocabulary": [
            {"word": "bandwidth", "translation": "ancho de banda"},
            {"word": "congestion", "translation": "congestión / saturación"},
            {"word": "collects", "translation": "recopila / reúne"}
        ]
    },
    {
        "id": 165,
        "type": "listening",
        "level": "medium",
        "text": "Helpdesk remote assistance allows technicians to control user computers. This capability must require explicit user authorization and be fully encrypted to prevent unauthorized administrative spying.",
        "question": "What is required before a technician can control a user computer remotely?",
        "options": [
            "Nothing, technicians have full automatic permission.",
            "Explicit user authorization and full encryption of the connection.",
            "An incremental backup to be scheduled first.",
            "A security audit approved by the CCN-CERT."
        ],
        "correctAnswer": 1,
        "explanation": "La asistencia remota exige el consentimiento expreso del usuario y conexiones cifradas para salvaguardar la privacidad y la seguridad.",
        "translation": "La asistencia remota del soporte técnico permite a los técnicos controlar los ordenadores de los usuarios. Esta capacidad debe requerir la autorización explícita del usuario y estar totalmente cifrada para evitar el espionaje administrativo no autorizado.",
        "vocabulary": [
            {"word": "remote assistance", "translation": "asistencia remota"},
            {"word": "spying", "translation": "espionaje"},
            {"word": "explicit", "translation": "explícito"}
        ]
    },
    {
        "id": 166,
        "type": "listening",
        "level": "medium",
        "text": "Cloud container technology, like Docker, packages applications and their dependencies together. Containers share the host operating system kernel, making them lightweight compared to full virtual machines.",
        "question": "What architectural component is shared by Docker containers to achieve lightweight hosting?",
        "options": [
            "Symmetric database replication keys.",
            "The physical host operating system kernel.",
            "The virtual proximity biometric scanners.",
            "DNSSEC qualified certificates."
        ],
        "correctAnswer": 1,
        "explanation": "Los contenedores comparten el mismo kernel del sistema operativo anfitrión, siendo mucho más ligeros y rápidos que las máquinas virtuales.",
        "translation": "La tecnología de contenedores en la nube, como Docker, empaqueta las aplicaciones y sus dependencias juntas. Los contenedores comparten el núcleo (kernel) del sistema operativo del host, lo que los hace ligeros en comparación con las máquinas virtuales completas.",
        "vocabulary": [
            {"word": "container", "translation": "contenedor"},
            {"word": "kernel", "translation": "núcleo / kernel"},
            {"word": "dependencies", "translation": "dependencias"}
        ]
    },
    {
        "id": 167,
        "type": "listening",
        "level": "medium",
        "text": "The ENS compliance assessment produces a formal declaration of conformity. This certificate must be published on the Electronic Office, demonstrating the public administration's commitment to security.",
        "question": "Where must the ENS declaration of conformity be published?",
        "options": [
            "In local helpdesk ticketing systems.",
            "On the official Electronic Office (Sede Electrónica).",
            "Inside the database transaction log files.",
            "Only in private backups stored offsite."
        ],
        "correctAnswer": 1,
        "explanation": "La declaración de conformidad con el ENS es pública y debe exhibirse en la Sede Electrónica del organismo administrativo.",
        "translation": "La evaluación de conformidad del ENS produce una declaración formal de conformidad. Este certificado debe publicarse en la Sede Electrónica, demostrando el compromiso de la administración pública con la seguridad.",
        "vocabulary": [
            {"word": "conformity", "translation": "conformidad"},
            {"word": "assessment", "translation": "evaluación / auditoría"},
            {"word": "commitment", "translation": "compromiso"}
        ]
    },
    {
        "id": 168,
        "type": "listening",
        "level": "medium",
        "text": "Under Ley 39/2015, citizens can act through representatives. This representation must be registered in the Electronic Registry of Apoderamientos to allow digital procedures on behalf of another person.",
        "question": "Where must citizen representation be registered to allow online procedures?",
        "options": [
            "In physical helpdesk books.",
            "In the Electronic Registry of Apoderamientos.",
            "Inside database index tables.",
            "On the network router cache."
        ],
        "correctAnswer": 1,
        "explanation": "Para actuar por medio de representante ante la administración pública, la representación debe acreditarse e inscribirse en el Registro Electrónico de Apoderamientos (REA).",
        "translation": "Con arreglo a la Ley 39/2015, los ciudadanos pueden actuar por medio de representantes. Esta representación debe inscribirse en el Registro Electrónico de Apoderamientos para permitir la realización de trámites digitales en nombre de otra persona.",
        "vocabulary": [
            {"word": "representatives", "translation": "representantes"},
            {"word": "apoderamientos", "translation": "apoderamientos / delegación de poderes"},
            {"word": "on behalf of", "translation": "en nombre de"}
        ]
    },
    {
        "id": 169,
        "type": "listening",
        "level": "medium",
        "text": "ITIL problem management includes root cause analysis. While incident management focuses on restoring service quickly, problem management investigates underlying causes to prevent future recurrence.",
        "question": "What is the primary focus of ITIL problem management?",
        "options": [
            "To restore service as quickly as possible.",
            "To investigate underlying root causes and prevent future recurrence.",
            "To buy new server physical hard drives.",
            "To configure firewall security rules."
        ],
        "correctAnswer": 1,
        "explanation": "La gestión de problemas (Problem Management) busca descubrir la causa raíz de los fallos para evitar que vuelvan a suceder, diferenciándose de la gestión de incidencias que prioriza la rapidez de recuperación.",
        "translation": "La gestión de problemas de ITIL incluye el análisis de la causa raíz. Mientras que la gestión de incidencias se centra en restaurar el servicio rápidamente, la gestión de problemas investiga las causas subyacentes para evitar que se repitan en el futuro.",
        "vocabulary": [
            {"word": "problem management", "translation": "gestión de problemas"},
            {"word": "root cause analysis", "translation": "análisis de la causa raíz"},
            {"word": "underlying", "translation": "subyacente"}
        ]
    },
    {
        "id": 170,
        "type": "listening",
        "level": "medium",
        "text": "Database backup verification requires restoring backups to isolated testing servers and verifying data integrity. Untested backups are a major administrative risk, as data corruption might go undetected.",
        "question": "How is database backup verification performed securely?",
        "options": [
            "By deleting active database tables randomly.",
            "By restoring backups to isolated testing servers and verifying data integrity.",
            "By sharing logs publicly on open platforms.",
            "By replacing physical firewalls with routers."
        ],
        "correctAnswer": 1,
        "explanation": "La única forma fiable de verificar una copia de seguridad es restaurarla periódicamente en un entorno de pruebas y comprobar que la información no esté corrupta.",
        "translation": "La verificación de las copias de seguridad de las bases de datos requiere restaurar las copias en servidores de prueba aislados y verificar la integridad de los datos. Las copias de seguridad que no se prueban representan un grave riesgo administrativo, ya que la corrupción de los datos puede pasar desapercibida.",
        "vocabulary": [
            {"word": "verification", "translation": "verificación / comprobación"},
            {"word": "corruption", "translation": "corrupción (de datos)"},
            {"word": "isolated", "translation": "aislado"}
        ]
    }
]

# EXAM LISTENING (171-200)
exam_listening = [
    {
        "id": 171,
        "type": "listening",
        "level": "exam",
        "text": "Database transaction durability guarantees that committed changes survive unexpected operating system crashes. The DBMS achieves durability by writing transactions to a physical write-ahead log (WAL) on disk.",
        "question": "How does a database management system achieve transactional durability?",
        "options": [
            "By storing pages in RAM cache indefinitely.",
            "By writing transactions to a physical write-ahead log (WAL) on non-volatile disk.",
            "By utilizing asymmetric keys for every query.",
            "By automating incident ticket logs on helpdesk."
        ],
        "correctAnswer": 1,
        "explanation": "La durabilidad (durability) de ACID se garantiza persistiendo las transacciones en un registro físico previo de escritura en disco (WAL) antes de confirmar el éxito.",
        "translation": "La durabilidad de las transacciones de bases de datos garantiza que los cambios confirmados sobrevivan a caídas inesperadas del sistema operativo. El DBMS consigue la durabilidad escribiendo las transacciones en un registro de escritura anticipada (WAL) físico en el disco.",
        "vocabulary": [
            {"word": "durability", "translation": "durabilidad"},
            {"word": "committed", "translation": "confirmado / consolidado (commit)"},
            {"word": "write-ahead log", "translation": "registro de escritura anticipada (WAL)"}
        ]
    },
    {
        "id": 172,
        "type": "listening",
        "level": "exam",
        "text": "DNSSEC prevents DNS spoofing by validating signature chains. The validation starts at the local system, queries the recursive resolver, and traces signatures up to the root domain zone anchor.",
        "question": "Where does a DNSSEC validation process trace signatures up to?",
        "options": [
            "To the local database primary key.",
            "To the root domain zone trust anchor.",
            "To the backup offsite cold repository.",
            "To the helpdesk incident log ticket."
        ],
        "correctAnswer": 1,
        "explanation": "La cadena de confianza de DNSSEC se valida de forma ascendente hasta llegar a la clave pública de confianza de la zona raíz (root zone anchor).",
        "translation": "DNSSEC evita la suplantación de identidad DNS (DNS spoofing) mediante la validación de cadenas de firmas. La validación se inicia en el sistema local, realiza consultas al solucionador recursivo y rastrea las firmas hasta el anclaje de la zona del dominio raíz.",
        "vocabulary": [
            {"word": "signature chains", "translation": "cadenas de firmas"},
            {"word": "trust anchor", "translation": "anclaje de confianza"},
            {"word": "traces up to", "translation": "rastrea / remonta hasta"}
        ]
    },
    {
        "id": 173,
        "type": "listening",
        "level": "exam",
        "text": "BGP route hijacking occurs when malicious networks advertise IP address spaces they do not own. Administrations mitigate this threat by using RPKI to cryptographically validate route origin authorizations.",
        "question": "What routing threat is mitigated by using cryptographically signed RPKI origin authorizations?",
        "options": [
            "Database transactional index locks.",
            "BGP route hijacking (unauthorized IP route advertisements).",
            "Slow data restoration speeds on backups.",
            "Unauthorized biometric access to server rooms."
        ],
        "correctAnswer": 1,
        "explanation": "El secuestro de rutas BGP (route hijacking) se previene mediante RPKI, que permite verificar digitalmente qué sistema autónomo (AS) está autorizado a anunciar qué prefijos IP.",
        "translation": "El secuestro de rutas BGP (Border Gateway Protocol) se produce cuando redes maliciosas anuncian espacios de direcciones IP de los que no son propietarias. Las administraciones mitigan esta amenaza utilizando RPKI para validar criptográficamente las autorizaciones de origen de las rutas.",
        "vocabulary": [
            {"word": "route hijacking", "translation": "secuestro / desvío de rutas"},
            {"word": "advertise", "translation": "anunciar"},
            {"word": "origin authorizations", "translation": "autorizaciones de origen"}
        ]
    },
    {
        "id": 174,
        "type": "listening",
        "level": "exam",
        "text": "The operational recovery requirements are defined by RTO and RPO. An RTO of one hour means operations must resume within one hour, while an RPO of ten minutes indicates that at most ten minutes of data can be lost.",
        "question": "What does a Recovery Point Objective (RPO) of ten minutes indicate?",
        "options": [
            "The database server has ten active nodes.",
            "At most ten minutes of generated database transaction data can be lost.",
            "The system must be fully restored within ten minutes of a crash.",
            "Citizens are restricted from logging procedures for ten minutes."
        ],
        "correctAnswer": 1,
        "explanation": "Un RPO de 10 minutos indica que la pérdida máxima aceptable de transacciones no guardadas es de 10 minutos de trabajo.",
        "translation": "Los requisitos operativos de recuperación se definen mediante RTO y RPO. Un RTO de una hora significa que las operaciones deben reanudarse en un plazo de una hora, mientras que un RPO de diez minutos indica que, como máximo, pueden perderse diez minutos de datos.",
        "vocabulary": [
            {"word": "resume", "translation": "reanudarse / restablecerse"},
            {"word": "RPO", "translation": "objetivo de punto de recuperación"},
            {"word": "at most", "translation": "como máximo / a lo sumo"}
        ]
    },
    {
        "id": 175,
        "type": "listening",
        "level": "exam",
        "text": "ENS segregation rules block development environments from connecting to production databases. Real citizen records must never be stored in development systems; developers should use masked dummy data.",
        "question": "What type of data should developers use in development databases under ENS segregation rules?",
        "options": [
            "Real citizen records copied from production backups.",
            "Masked dummy data.",
            "Unencrypted digital certificates of public servants.",
            "Symmetric database replication transaction keys."
        ],
        "correctAnswer": 1,
        "explanation": "El ENS prohíbe el uso de datos reales de carácter personal en entornos no productivos; se deben aplicar técnicas de enmascaramiento o anonimización.",
        "translation": "Las normas de segregación del ENS impiden que los entornos de desarrollo se conecten a las bases de datos de producción. Los registros reales de los ciudadanos nunca deben almacenarse en los sistemas de desarrollo; los desarrolladores deben utilizar datos ficticios enmascarados.",
        "vocabulary": [
            {"word": "segregation rules", "translation": "normas de segregación"},
            {"word": "masked data", "translation": "datos enmascarados / anonimizados"},
            {"word": "dummy data", "translation": "datos ficticios / de prueba"}
        ]
    },
    {
        "id": 176,
        "type": "listening",
        "level": "exam",
        "text": "Spanish Ley 39/2015 establishes exceptions for electronic notifications. Notifications are excluded from electronic communication if they contain physical presentation elements, like envelopes or paper return coupons.",
        "question": "Which of the following is an exception to electronic notification under Ley 39/2015?",
        "options": [
            "Any notification issued to corporate public entities.",
            "Notifications containing physical presentation elements (e.g. return coupons).",
            "Notifications containing SQL database schema definitions.",
            "All administrative resolutions, which must be physical by default."
        ],
        "correctAnswer": 1,
        "explanation": "La ley contempla que las notificaciones no se realizarán por medios electrónicos cuando el acto vaya acompañado de elementos físicos no digitalizables.",
        "translation": "La Ley española 39/2015 establece excepciones para las notificaciones electrónicas. Las notificaciones quedan excluidas de la comunicación electrónica si contienen elementos de presentación física, como sobres o cupones de respuesta en papel.",
        "vocabulary": [
            {"word": "exceptions", "translation": "excepciones"},
            {"word": "paper return coupons", "translation": "cupones de retorno en papel"},
            {"word": "excluded", "translation": "excluido / exento"}
        ]
    },
    {
        "id": 177,
        "type": "listening",
        "level": "exam",
        "text": "OAuth 2.0 access tokens should utilize JSON Web Tokens (JWT) signed using RS256 algorithms. This allows administrative APIs to verify tokens locally using public keys, without querying the auth server.",
        "question": "What is a major performance benefit of utilizing signed JSON Web Tokens (JWT) in API portals?",
        "options": [
            "They physically speed up fiber internet connections.",
            "They allow APIs to verify tokens locally using public keys, avoiding database queries.",
            "They automatically update database schema indexes.",
            "They delete helpdesk ticket histories automatically."
        ],
        "correctAnswer": 1,
        "explanation": "La firma criptográfica (como RS256) permite a las APIs de destino verificar la firma del JWT de forma autónoma con la clave pública, sin consultar constantemente al servidor de autorización.",
        "translation": "Los tokens de acceso de OAuth 2.0 deben utilizar JSON Web Tokens (JWT) firmados con algoritmos RS256. Esto permite a las API administrativas verificar los tokens localmente utilizando claves públicas, sin tener que consultar al servidor de autenticación.",
        "vocabulary": [
            {"word": "RS256 algorithm", "translation": "algoritmo RS256 (criptografía asimétrica)"},
            {"word": "verify locally", "translation": "verificar localmente / en local"},
            {"word": "performance benefit", "translation": "beneficio de rendimiento"}
        ]
    },
    {
        "id": 178,
        "type": "listening",
        "level": "exam",
        "text": "Disaster recovery using cold sites represents the longest Recovery Time Objective. The administrative staff must physically transport backup tape drives, install hardware racks, and configure operating systems from scratch.",
        "question": "Why does a disaster recovery plan utilizing a cold site require a long Recovery Time Objective (RTO)?",
        "options": [
            "Because cold sites are located in foreign countries.",
            "Because staff must physically transport backups, install hardware racks, and configure OS from scratch.",
            "Because cold sites rely on NoSQL databases exclusively.",
            "Because firewalls must be manually compiled before routing."
        ],
        "correctAnswer": 1,
        "explanation": "El RTO de un 'cold site' es alto (semanas) porque exige comprar/mover hardware físico, instalar sistemas operativos y restaurar todas las copias de seguridad manualmente.",
        "translation": "La recuperación ante desastres que utiliza centros de respaldo fríos (cold sites) representa el Objetivo de Tiempo de Recuperación (RTO) más largo. El personal administrativo debe transportar físicamente las unidades de cinta de copia de seguridad, instalar los racks de hardware y configurar los sistemas operativos desde cero.",
        "vocabulary": [
            {"word": "from scratch", "translation": "desde cero / de la nada"},
            {"word": "longest", "translation": "más largo / prolongado"},
            {"word": "transport", "translation": "transportar / trasladar"}
        ]
    },
    {
        "id": 179,
        "type": "listening",
        "level": "exam",
        "text": "The Principle of Technology Reuse in the Spanish public sector is managed through repositories like 'PAE'. Public entities must prioritize existing administrative platforms before commissioning proprietary software.",
        "question": "What repository must public entities prioritize to reuse administrative platforms under regulations?",
        "options": [
            "External public database clouds.",
            "PAE (Portal de Administración Electrónica) and directories like CTTI.",
            "The network switch routing table caches.",
            "The helpdesk ticketing resolved log files."
        ],
        "correctAnswer": 1,
        "explanation": "El Portal de Administración Electrónica (PAE) y el CTT (Centro de Transferencia de Tecnología) facilitan la reutilización de aplicaciones y servicios entre Administraciones.",
        "translation": "El Principio de Reutilización Tecnológica en el sector público español se gestiona a través de repositorios como el 'PAE'. Las entidades públicas deben priorizar las plataformas administrativas existentes antes de encargar software propietario.",
        "vocabulary": [
            {"word": "reuse", "translation": "reutilización / reuso"},
            {"word": "commissioning", "translation": "encargar / contratar el desarrollo"},
            {"word": "PAE", "translation": "Portal de Administración Electrónica"}
        ]
    },
    {
        "id": 180,
        "type": "listening",
        "level": "exam",
        "text": "Database replication lag in high-concurrency systems is managed using semi-synchronous replication. This ensures at least one read-only replica records database transactions before the master returns success.",
        "question": "How does semi-synchronous replication guarantee data consistency in database clusters?",
        "options": [
            "By locking all database columns permanently.",
            "By ensuring at least one replica records the transaction before the master confirms success.",
            "By running full backups every five minutes.",
            "By replacing IP addresses with dynamic domain structures."
        ],
        "correctAnswer": 1,
        "explanation": "La replicación semiasíncrona (semi-synchronous) asegura que al menos una réplica acuse recibo del log de transacciones antes de confirmar la operación, limitando la pérdida de datos.",
        "translation": "El retraso de replicación de bases de datos en sistemas de alta concurrencia se gestiona mediante la replicación semiasíncrona. Esto garantiza que al menos una réplica de sólo lectura registre las transacciones de la base de datos antes de que el maestro confirme el éxito.",
        "vocabulary": [
            {"word": "semi-synchronous", "translation": "semiasíncrona"},
            {"word": "lag", "translation": "retraso / desfase"},
            {"word": "returns success", "translation": "confirma éxito / retorna éxito"}
        ]
    },
    {
        "id": 181,
        "type": "listening",
        "level": "exam",
        "text": "Under ENS High profile, security event logging must be secured against tampering. Administrators must route all syslog events to write-once read-many (WORM) storage or central secure SIEM clusters.",
        "question": "How must security event logs be protected against tampering under ENS High profile?",
        "options": [
            "By storing them in local workstation browser cookies.",
            "By routing them to write-once read-many (WORM) storage or secure central SIEM clusters.",
            "By deleting event log files every ninety days.",
            "By sharing them publicly on open administrative web portals."
        ],
        "correctAnswer": 1,
        "explanation": "Para evitar la manipulación de registros de auditoría por atacantes o usuarios privilegiados, el ENS exige centralizar los logs en sistemas inalterables tipo WORM o en plataformas SIEM seguras.",
        "translation": "Con arreglo al perfil Alto del ENS, el registro de eventos de seguridad debe protegerse contra manipulaciones. Los administradores deben enrutar todos los eventos syslog a dispositivos de almacenamiento de escritura única y lectura múltiple (WORM) o a clústeres SIEM centrales seguros.",
        "vocabulary": [
            {"word": "tampering", "translation": "manipulación / alteración maliciosa"},
            {"word": "write-once read-many", "translation": "escritura única y lectura múltiple (WORM)"},
            {"word": "syslog", "translation": "registro de eventos del sistema (syslog)"}
        ]
    },
    {
        "id": 182,
        "type": "listening",
        "level": "exam",
        "text": "Spanish Ley 40/2015 requires all electronic signatures used in administrative actions be validated via qualified signature validation services. Validation guarantees the certificate was active and not revoked.",
        "question": "What is verified by a qualified electronic signature validation service under Ley 40/2015?",
        "options": [
            "The physical bandwidth speed of network interfaces.",
            "That the digital certificate was active and not revoked at the time of signing.",
            "The number of indexing keys in relational tables.",
            "The physical temperature of the server room processors."
        ],
        "correctAnswer": 1,
        "explanation": "Las plataformas de validación (como @firma) verifican de forma automática la autenticidad, la integridad y la vigencia temporal (no revocación) de las firmas y certificados electrónicos.",
        "translation": "La Ley española 40/2015 exige que todas las firmas electrónicas utilizadas en las actuaciones administrativas sean validadas a través de servicios cualificados de validación de firmas. La validación garantiza que el certificado estaba activo y no revocado.",
        "vocabulary": [
            {"word": "revoked", "translation": "revocado / anulado"},
            {"word": "actions", "translation": "actuaciones / resoluciones"},
            {"word": "validation services", "translation": "servicios de validación"}
        ]
    },
    {
        "id": 183,
        "type": "listening",
        "level": "exam",
        "text": "Network security audits using penetration testing must be scheduled during low-usage windows. This restriction prevents testing operations from disrupting active administrative systems and database servers.",
        "question": "When should network penetration testing be executed to prevent disruption?",
        "options": [
            "During peak administrative working hours.",
            "During low-usage windows (e.g. weekends or night hours).",
            "Only when the server room cooling system fails.",
            "Whenever the helpdesk queue size is largest."
        ],
        "correctAnswer": 1,
        "explanation": "El pentesting simula ciberataques reales y se programa en ventanas de baja actividad para evitar cortes accidentales o degradación de servicios críticos en horas de trabajo.",
        "translation": "Las auditorías de seguridad de red que utilicen pruebas de penetración deben programarse durante ventanas de bajo uso. Esta restricción evita que las operaciones de prueba afecten a los sistemas administrativos activos y a los servidores de bases de datos.",
        "vocabulary": [
            {"word": "low-usage windows", "translation": "ventanas de bajo uso / horas de baja actividad"},
            {"word": "disrupting", "translation": "interrumpir / causar molestias a"},
            {"word": "scheduled", "translation": "programado"}
        ]
    },
    {
        "id": 184,
        "type": "listening",
        "level": "exam",
        "text": "GDPR data minimization mandates that public databases purge historical records that are no longer necessary. Automated cron tasks must execute deletion scripts once legal conservation periods end.",
        "question": "What mechanism should be used to enforce data minimization purging in public databases?",
        "options": [
            "Manual database table deletions performed by support technicians.",
            "Automated cron tasks executing deletion scripts after conservation periods end.",
            "Sharing old records on public open platforms.",
            "Encrypting old tables using symmetric keys indefinitely."
        ],
        "correctAnswer": 1,
        "explanation": "El principio de minimización y limitación del plazo de conservación exige implementar purgas automatizadas (scripts/cron) de registros históricos una vez vencido el periodo legal de retención.",
        "translation": "La minimización de datos del RGPD obliga a las bases de datos públicas a depurar los registros históricos que ya no sean necesarios. Tareas programadas (cron) automatizadas deben ejecutar scripts de eliminación una vez finalizados los periodos legales de conservación.",
        "vocabulary": [
            {"word": "purge", "translation": "depurar / purgar"},
            {"word": "cron tasks", "translation": "tareas programadas / tareas cron"},
            {"word": "conservation periods", "translation": "periodos de conservación"}
        ]
    },
    {
        "id": 185,
        "type": "listening",
        "level": "exam",
        "text": "Database transaction checkpoints reduce recovery times. In write-ahead logging systems, the recovery process only needs to read WAL records starting from the last checkpoint, accelerating restart speeds.",
        "question": "How do database checkpoints accelerate system recovery times after a sudden crash?",
        "options": [
            "By deleting the write-ahead log files completely.",
            "By restricting the recovery process to WAL records generated after the last checkpoint.",
            "By duplicating columns into NoSQL database layers.",
            "By bypass the network routing firewall security rules."
        ],
        "correctAnswer": 1,
        "explanation": "Al reiniciar la base de datos tras una caída, el motor solo necesita procesar el WAL desde el último checkpoint consolidado, ahorrando mucho tiempo de recuperación.",
        "translation": "Los puntos de control (checkpoints) de las transacciones de las bases de datos reducen los tiempos de recuperación. En los sistemas de registro de escritura anticipada, el proceso de recuperación sólo necesita leer los registros WAL a partir del último punto de control, acelerando las velocidades de reinicio.",
        "vocabulary": [
            {"word": "checkpoints", "translation": "puntos de control"},
            {"word": "restart speeds", "translation": "velocidad de reinicio"},
            {"word": "accelerate", "translation": "acelerar / agilizar"}
        ]
    },
    {
        "id": 186,
        "type": "listening",
        "level": "exam",
        "text": "ITIL service availability calculates MTTR as the average time required to repair a failed hardware component. A high MTTR implies slow support workflows or lack of redundant components on-premises.",
        "question": "What does a high Mean Time to Repair (MTTR) indicate inside an ITIL service design audit?",
        "options": [
            "Extremely fast database replication and clustering.",
            "Slow support workflows or a lack of redundant hardware components on-premises.",
            "High availability network routing using VRRP protocols.",
            "A high number of qualified electronic signatures validated."
        ],
        "correctAnswer": 1,
        "explanation": "Un MTTR elevado (tiempo medio de reparación) refleja procesos de soporte ineficientes, falta de personal técnico o ausencia de repuestos/redistribución automática de hardware.",
        "translation": "La disponibilidad del servicio ITIL calcula el MTTR como el tiempo medio necesario para reparar un componente de hardware defectuoso. Un MTTR elevado implica flujos de trabajo de soporte lentos o la falta de componentes redundantes en las instalaciones locales.",
        "vocabulary": [
            {"word": "MTTR", "translation": "Tiempo medio de reparación"},
            {"word": "high", "translation": "alto / elevado"},
            {"word": "lack of", "translation": "falta de / carencia de"}
        ]
    },
    {
        "id": 187,
        "type": "listening",
        "level": "exam",
        "text": "A hybrid cloud solution maintains data sovereignty. Public administrations run their frontend portals on public cloud platforms to scale, while routing database transactions securely to on-premises servers.",
        "question": "How is citizen data sovereignty preserved in a hybrid cloud frontend-backend architecture?",
        "options": [
            "By storing all database transaction records in open public cloud buckets.",
            "By hosting frontend portals on public clouds while storing transactions on secure on-premises servers.",
            "By replacing qualified digital certificates with simple unencrypted passwords.",
            "By disabling virtual private networks between public and private clouds."
        ],
        "correctAnswer": 1,
        "explanation": "La soberanía del dato (data sovereignty) se asegura almacenando las transacciones y bases de datos sensibles en servidores locales bajo control del organismo, delegando a la nube el balanceo web externo.",
        "translation": "Una solución de nube híbrida mantiene la soberanía de los datos. Las administraciones públicas ejecutan sus portales de interfaz de usuario (frontend) en plataformas de nube pública para escalar, al tiempo que enrutan las transacciones de bases de datos de forma segura a servidores locales.",
        "vocabulary": [
            {"word": "sovereignty", "translation": "soberanía"},
            {"word": "frontend", "translation": "interfaz de usuario / frontend"},
            {"word": "routing securely", "translation": "enrutamiento seguro / enrutar de forma segura"}
        ]
    },
    {
        "id": 188,
        "type": "listening",
        "level": "exam",
        "text": "ENS Very High incident status triggers immediate reporting mandates. Public entities must report the incident to CCN-CERT and notify the National Cryptologic Center within a maximum timeframe of one hour.",
        "question": "What is the maximum reporting window to notify CCN-CERT of a Very High incident under the ENS?",
        "options": [
            "Within 72 hours.",
            "Within a maximum timeframe of one hour.",
            "Only during the next scheduled security audit.",
            "Within twenty-four calendar days."
        ],
        "correctAnswer": 1,
        "explanation": "Los incidentes de categoría Muy Alta o de impacto crítico deben notificarse al CCN-CERT de manera inmediata en un plazo máximo de 1 hora.",
        "translation": "El estado de incidente Muy Alto del ENS activa mandatos de notificación inmediata. Las entidades públicas deben informar del incidente al CCN-CERT y notificar al Centro Criptológico Nacional en un plazo máximo de una hora.",
        "vocabulary": [
            {"word": "Very High incident", "translation": "incidente Muy Alto"},
            {"word": "timeframe", "translation": "plazo de tiempo"},
            {"word": "maximum", "translation": "máximo"}
        ]
    },
    {
        "id": 189,
        "type": "listening",
        "level": "exam",
        "text": "Under Ley 39/2015, if a citizen decides to change their preferred notification channel from physical to electronic, the administration must apply this preference to all active procedures within ten days.",
        "question": "How many days does the administration have to apply a notification preference change under Ley 39/2015?",
        "options": [
            "Within ten working days.",
            "Within ten calendar days.",
            "Immediately in under ninety minutes.",
            "Only when the procedure is completely resolved."
        ],
        "correctAnswer": 1,
        "explanation": "Cuando el interesado solicita un cambio en el canal o medio de notificación, la administración debe aplicarlo a los plazos y procedimientos activos en un margen de 10 días hábiles.",
        "translation": "Con arreglo a la Ley 39/2015, si un ciudadano decide cambiar su canal de notificación preferido de físico a electrónico, la administración debe aplicar esta preferencia a todos los procedimientos activos en un plazo de diez días hábiles.",
        "vocabulary": [
            {"word": "preference change", "translation": "cambio de preferencia"},
            {"word": "active procedures", "translation": "procedimientos / trámites activos"},
            {"word": "days", "translation": "días (hábiles en este contexto)"}
        ]
    },
    {
        "id": 190,
        "type": "listening",
        "level": "exam",
        "text": "A SIEM system consolidates security posture by correlating server logs with firewall traffic alerts. If a server registers three failed administrative logins and a subsequent database export, SIEM triggers a High alert.",
        "question": "Which security anomaly would trigger a High SIEM alert based on log correlation?",
        "options": [
            "An incremental backup script executing successfully.",
            "Three failed logins followed by an immediate database export operation.",
            "A public citizen logging into the Sede Electrónica.",
            "A helpdesk technician resolving a low-priority configuration ticket."
        ],
        "correctAnswer": 1,
        "explanation": "La correlación de eventos en un SIEM detecta comportamientos sospechosos encadenados, como intentos de sesión fallidos seguidos de extracción masiva de datos, y los prioriza.",
        "translation": "Un sistema SIEM consolida el estado de la seguridad correlacionando los registros del servidor con las alertas de tráfico del cortafuegos. Si un servidor registra tres inicios de sesión administrativos fallidos y una exportación posterior de base de datos, el SIEM activa una alerta Alta.",
        "vocabulary": [
            {"word": "correlating", "translation": "correlacionar"},
            {"word": "failed logins", "translation": "inicios de sesión fallidos"},
            {"word": "alert", "translation": "alerta / advertencia"}
        ]
    },
    {
        "id": 191,
        "type": "listening",
        "level": "exam",
        "text": "Database replication using multi-master topologies introduces conflict resolution challenges. If two masters update the same row simultaneously, the system must utilize timestamp ordering or primary key priority rules.",
        "question": "What is a main operational challenge of using multi-master database replication?",
        "options": [
            "Write operations are restricted to read-only replicas.",
            "Conflict resolution when two master nodes update the same row simultaneously.",
            "Automated incremental backups are blocked from running.",
            "Qualified electronic signatures are rendered invalid."
        ],
        "correctAnswer": 1,
        "explanation": "El principal reto de un diseño multi-maestro es resolver los conflictos de actualización simultánea o inconsistencias entre los nodos escritores.",
        "translation": "La replicación de bases de datos mediante topologías multimaestro introduce retos en la resolución de conflictos. Si dos maestros actualizan la misma fila simultáneamente, el sistema debe utilizar la ordenación de marcas de tiempo o las reglas de prioridad de claves primarias.",
        "vocabulary": [
            {"word": "conflict resolution", "translation": "resolución de conflictos"},
            {"word": "simultaneously", "translation": "simultáneamente / a la vez"},
            {"word": "row", "translation": "fila"}
        ]
    },
    {
        "id": 192,
        "type": "listening",
        "level": "exam",
        "text": "The ENS mandates that all web portals use HTTPS with TLS version 1.3. Legacy protocols like SSL version 3 or TLS version 1.0 are strictly forbidden due to known cryptographic weaknesses.",
        "question": "Which network protocol is forbidden under ENS web security standards?",
        "options": [
            "TLS version 1.3.",
            "Legacy protocols like SSL version 3 or TLS version 1.0.",
            "DNSSEC signed records.",
            "VRRP virtual routers."
        ],
        "correctAnswer": 1,
        "explanation": "El ENS obliga a desactivar protocolos criptográficos antiguos y vulnerables como SSLv3, TLS 1.0 y 1.1, imponiendo TLS 1.2 o 1.3.",
        "translation": "El ENS exige que todos los portales web utilicen HTTPS con TLS versión 1.3. Los protocolos heredados como SSL versión 3 o TLS versión 1.0 están estrictamente prohibidos debido a las debilidades criptográficas conocidas.",
        "vocabulary": [
            {"word": "forbidden", "translation": "prohibido"},
            {"word": "legacy protocols", "translation": "protocolos heredados / antiguos"},
            {"word": "weaknesses", "translation": "debilidades / vulnerabilidades"}
        ]
    },
    {
        "id": 193,
        "type": "listening",
        "level": "exam",
        "text": "The Spanish LOPDGDD guarantees the right to digital disconnection. It prevents administrations from sending mandatory business communications or active task requests to public servants during holiday periods.",
        "question": "What workplace protection is guaranteed by the right to digital disconnection under LOPDGDD?",
        "options": [
            "Automatic promotion of support technicians.",
            "Freedom from receiving mandatory business communications or tasks during holidays.",
            "Unrestricted access to download personal databases.",
            "No requirement to perform database backups."
        ],
        "correctAnswer": 1,
        "explanation": "El derecho a la desconexión digital protege al trabajador público de no tener que responder a correos o encargos de trabajo durante periodos de vacaciones y días de descanso.",
        "translation": "La LOPDGDD española garantiza el derecho a la desconexión digital. Impide a las administraciones enviar comunicaciones de trabajo obligatorias o solicitudes de tareas activas a los empleados públicos durante los periodos de vacaciones.",
        "vocabulary": [
            {"word": "disconnection", "translation": "desconexión"},
            {"word": "workplace protection", "translation": "protección en el entorno de trabajo"},
            {"word": "holiday periods", "translation": "periodos de vacaciones"}
        ]
    },
    {
        "id": 194,
        "type": "listening",
        "level": "exam",
        "text": "Virtual Router Redundancy Protocol (VRRP) manages router availability. VRRP assigns a shared virtual IP address to a router group. If the master router crashes, a backup router assumes the IP in milliseconds.",
        "question": "What happens if a master router crashes in a VRRP network group?",
        "options": [
            "The network switch deletes the routing tables.",
            "A backup router assumes the shared virtual IP address in milliseconds.",
            "All database replication nodes are turned off.",
            "Helpdesk ticketing is disabled until the router is repaired."
        ],
        "correctAnswer": 1,
        "explanation": "Bajo VRRP, ante el fallo del router maestro (master), uno de respaldo (backup) asume la IP virtual compartida de forma automática y casi instantánea.",
        "translation": "El Protocolo de Redundancia de Enrutadores Virtuales (VRRP) gestiona la disponibilidad de los enrutadores. VRRP asigna una dirección IP virtual compartida a un grupo de enrutadores. Si el enrutador maestro falla, un enrutador de respaldo asume la IP en milisegundos.",
        "vocabulary": [
            {"word": "redundancy", "translation": "redundancia"},
            {"word": "assumes", "translation": "asume / adopta"},
            {"word": "crashes", "translation": "falla / cae"}
        ]
    },
    {
        "id": 195,
        "type": "listening",
        "level": "exam",
        "text": "Interoperability under the ENI dictates the use of open XML or JSON schemas for administrative document exchanges. This ensures that municipal, regional, and national systems read files uniformly.",
        "question": "Which data formats are mandated by the ENI to ensure interoperable document exchange?",
        "options": [
            "Proprietary binary database files.",
            "Open XML or JSON schemas.",
            "Symmetric database replication keys.",
            "Biometric scans saved on tape drives."
        ],
        "correctAnswer": 1,
        "explanation": "El Esquema Nacional de Interoperabilidad (ENI) promueve el uso de formatos y esquemas abiertos y estándares como XML o JSON para facilitar el intercambio de información.",
        "translation": "La interoperabilidad bajo el ENI dicta el uso de esquemas abiertos XML o JSON para el intercambio de documentos administrativos. Esto garantiza que los sistemas municipales, autonómicos y nacionales lean los archivos de forma uniforme.",
        "vocabulary": [
            {"word": "interoperability", "translation": "interoperabilidad"},
            {"word": "open schemas", "translation": "esquemas abiertos"},
            {"word": "exchange", "translation": "intercambio"}
        ]
    },
    {
        "id": 196,
        "type": "listening",
        "level": "exam",
        "text": "A zero trust architecture utilizes micro-segmentation. This practice separates secure network assets into highly isolated zones, requiring active authentication and policy authorization to pass between segments.",
        "question": "What network practice is utilized in Zero Trust architectures to isolate secure assets?",
        "options": [
            "Outsourcing the helpdesk ticketing completely.",
            "Micro-segmentation of networks into isolated zones.",
            "Symmetric replication of relational database tables.",
            "Weekly full backups of network route logs."
        ],
        "correctAnswer": 1,
        "explanation": "Zero Trust aplica microsegmentación para aislar recursos individuales de red en zonas independientes, validando cada conexión de forma pormenorizada.",
        "translation": "Una arquitectura de confianza cero utiliza la microsegmentación. Esta práctica separa los activos seguros de la red en zonas altamente aisladas, lo que requiere una autenticación activa y una autorización de políticas para pasar de un segmento a otro.",
        "vocabulary": [
            {"word": "micro-segmentation", "translation": "microsegmentación"},
            {"word": "assets", "translation": "activos / recursos"},
            {"word": "zero trust", "translation": "confianza cero"}
        ]
    },
    {
        "id": 197,
        "type": "listening",
        "level": "exam",
        "text": "Virtual Private Clouds isolate tenant environments. VPC security groups act as virtual firewalls at the host level, controlling both incoming and outgoing traffic based on specific port and IP whitelist rules.",
        "question": "What is the security role of a VPC security group in public cloud environments?",
        "options": [
            "To physically lock the hosting server room doors.",
            "To act as a virtual host-level firewall filtering incoming/outgoing traffic.",
            "To speed up database search query indexes.",
            "To automate the creation of helpdesk support tickets."
        ],
        "correctAnswer": 1,
        "explanation": "Los grupos de seguridad de la VPC funcionan como cortafuegos virtuales a nivel de instancia/host, filtrando el tráfico de red mediante reglas de puertos e IPs.",
        "translation": "Las nubes privadas virtuales aíslan los entornos de los inquilinos. Los grupos de seguridad de la VPC actúan como cortafuegos virtuales a nivel de host, controlando el tráfico tanto entrante como saliente basándose en reglas específicas de lista blanca de puertos e IP.",
        "vocabulary": [
            {"word": "security groups", "translation": "grupos de seguridad"},
            {"word": "whitelist", "translation": "lista blanca"},
            {"word": "tenant", "translation": "inquilino / usuario del servicio"}
        ]
    },
    {
        "id": 198,
        "type": "listening",
        "level": "exam",
        "text": "DoS flood attacks are mitigated by deploying Web Application Firewalls (WAF) and using Content Delivery Networks (CDNs) at the edge. CDNs absorb superfluous requests globally, protecting backend databases.",
        "question": "What component absorbs superfluous requests globally to protect backend databases from DoS attacks?",
        "options": [
            "An offsite cold backup tape drive.",
            "Content Delivery Networks (CDNs) deployed at the network edge.",
            "Relational database index keys.",
            "Biometric proximity scanners at the datacenter doors."
        ],
        "correctAnswer": 1,
        "explanation": "Las redes de distribución de contenido (CDNs) distribuidas globalmente pueden absorber y mitigar el tráfico espurio masivo propio de ataques DoS/DDoS.",
        "translation": "Los ataques de inundación DoS se mitigan desplegando Cortafuegos de Aplicaciones Web (WAF) y utilizando Redes de Distribución de Contenidos (CDNs) en el borde de la red. Las CDNs absorben las solicitudes superfluas a nivel global, protegiendo las bases de datos del backend.",
        "vocabulary": [
            {"word": "absorb", "translation": "absorber / mitigar"},
            {"word": "Content Delivery Network", "translation": "Red de distribución de contenidos (CDN)"},
            {"word": "flood attacks", "translation": "ataques de inundación / saturación"}
        ]
    },
    {
        "id": 199,
        "type": "listening",
        "level": "exam",
        "text": "Database query optimization under high concurrency utilizes connection pooling. Pools reuse active database connections, eliminating the performance overhead of opening a new TCP socket for every transaction.",
        "question": "How does database connection pooling improve performance under high concurrency?",
        "options": [
            "By encrypting database tables using qualified certificates.",
            "By re-using active database connections, avoiding the overhead of opening TCP sockets.",
            "By deleting old log files dynamically.",
            "By running incremental backups every minute."
        ],
        "correctAnswer": 1,
        "explanation": "El connecion pooling (grupo de conexiones) evita la penalización de rendimiento de abrir y cerrar sockets TCP para cada consulta SQL al reutilizar un conjunto preestablecido de conexiones.",
        "translation": "La optimización de consultas de bases de datos bajo alta concurrencia utiliza la agrupación de conexiones (connection pooling). Los grupos reutilizan conexiones de base de datos activas, lo que elimina la sobrecarga de rendimiento que supone abrir un nuevo zócalo (socket) TCP para cada transacción.",
        "vocabulary": [
            {"word": "connection pooling", "translation": "agrupación de conexiones / pool de conexiones"},
            {"word": "overhead", "translation": "sobrecarga / penalización de rendimiento"},
            {"word": "sockets", "translation": "sockets / conectores"}
        ]
    },
    {
        "id": 200,
        "type": "listening",
        "level": "exam",
        "text": "ITIL incident logs are reviewed during SLA compliance audits. If helpdesk metrics register more than five percent of SLA breaches, administrators must initiate problem management to identify chronic software failures.",
        "question": "What action is triggered if SLA compliance audits reveal over five percent breaches in incident logs?",
        "options": [
            "All physical server hardware is replaced immediately.",
            "Initiating ITIL problem management to identify chronic software failures.",
            "Migrating the databases to public cloud buckets without backup.",
            "Disabling qualified electronic signatures in administrative resolutions."
        ],
        "correctAnswer": 1,
        "explanation": "Si se supera el umbral tolerable de incumplimientos de SLA (por ejemplo, >5%), se debe iniciar una investigación de la gestión de problemas para erradicar las causas recurrentes.",
        "translation": "Los registros de incidencias de ITIL se revisan durante las auditorías de cumplimiento de los SLA. Si las métricas de soporte registran más de un cinco por ciento de incumplimientos de los SLA, los administradores deben iniciar la gestión de problemas para identificar fallos crónicos de software.",
        "vocabulary": [
            {"word": "compliance audits", "translation": "auditorías de cumplimiento / conformidad"},
            {"word": "breaches", "translation": "incumplimientos"},
            {"word": "chronic", "translation": "crónico / recurrente"}
        ]
    }
]

# ==========================================
# TS GENERATION & COMBINING LOGIC
# ==========================================

print("Combining new questions...")
all_new_questions = (
    easy_reading + medium_reading + exam_reading +
    easy_listening + medium_listening + exam_listening
)

print(f"Loaded {len(all_new_questions)} new questions.")

# Let's verify no duplicate IDs and that they start exactly at 61 and end at 200
ids = [q["id"] for q in all_new_questions]
if min(ids) != 61 or max(ids) != 200:
    print(f"Error: New questions IDs are wrong. Min: {min(ids)}, Max: {max(ids)}")
    sys.exit(1)
if len(set(ids)) != len(ids):
    print("Error: Duplicate IDs found in new questions!")
    sys.exit(1)

# Format to beautiful TS objects
formatted_questions = []
for q in all_new_questions:
    # Escape single quotes in text fields
    text_esc = q["text"].replace("'", "\\'")
    question_esc = q["question"].replace("'", "\\'")
    explanation_esc = q["explanation"].replace("'", "\\'")
    translation_esc = q["translation"].replace("'", "\\'")
    
    options_esc = [opt.replace("'", "\\'") for opt in q["options"]]
    
    vocab_text = ",\n      ".join([f"{{ word: '{v['word'].replace('\'', '\\\'')}', translation: '{v['translation'].replace('\'', '\\\'')}' }}" for v in q["vocabulary"]])
    
    q_str = f"""  {{
    id: {q['id']},
    type: '{q['type']}',
    level: '{q['level']}',
    text: '{text_esc}',
    question: '{question_esc}',
    options: [
      '{options_esc[0]}',
      '{options_esc[1]}',
      '{options_esc[2]}',
      '{options_esc[3]}'
    ],
    correctAnswer: {q['correctAnswer']},
    explanation: '{explanation_esc}',
    translation: '{translation_esc}',
    vocabulary: [
      {vocab_text}
    ]
  }}"""
    formatted_questions.append(q_str)

new_questions_ts_block = ",\n".join(formatted_questions)

# Now, we combine the original questions text and the new questions text!
combined_questions_file_content = f"""import type {{ Question }} from '../types/question';

export const questions: Question[] = [
  {original_questions_text},
  
  // =========================================================================
  // ADDITIONAL EXPANDED QUESTIONS (61-200)
  // Focusing on Medium and Exam levels with high-quality IT/Public Admin topics
  // =========================================================================
  
{new_questions_ts_block}
];
"""

print(f"Writing combined questions to {original_path}...")
with open(original_path, "w", encoding="utf-8") as f:
    f.write(combined_questions_file_content)

print("SUCCESS: 200 questions generated and saved!")
