\# Architecture Overview



Client → FastAPI → RabbitMQ → Worker → Database → API → Client



Components:

\- FastAPI (Stateless API Layer)

\- RabbitMQ (Message Broker)

\- Worker Nodes (Horizontally Scalable)

\- SQLite/PostgreSQL (Persistence)

\- Logging Layer

