# Gestion de libros

Este es un sistema para el almacenamiento de libros, por titulo, genero, autor, editorial, año, cantidad de páginas, ISBN, costo en USD, resumen y un código único de identificacion ID. 
Se puede crear, editar, eliminar y listar los libros.

## Tecnologías utilizadas
- Docker
- Docker Compose
- Debian
- Apache2 + mod_wsgi
- Flask
- MongoDB 7

## Arquitectura
```mermaid
flowchart LR
    U["Navegador (Host)"] -->|HTTP :8080| W["web_libreria<br/>Apache (:80) + mod_wsgi + Flask"]
    subgraph Red ["Red bridge: tp_red"]
        W -->|pymongo :27017| DB["db_libreria<br/>MongoDB 7 (:27017)"]
    end
    DB --> V[("Volumen: mongo_data<br/>/data/db")]
```

## Cómo ejecutarlo 
### Requisitos
- Docker
- Docker Compose

### Ejecutar los comandos
```bash 
cp .env.example .env
docker compose up -d --build
```
### Las Urls:
- http://localhost:8080/ -> para acceder la aplicación
- http://localhost:8080/ping -> para chequear la conexión con la base de datos