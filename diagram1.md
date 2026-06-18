
```mermaid
flowchart TD

    User["👤 Client / User"]

    API["🚀 FastAPI Endpoint"]

    SchemaIn["📥 PostBase Schema
    (Validate Request Data)"]

    Model["🗄️ DBPost Model
    SQLAlchemy"]

    DB["💾 SQLite Database
    blogs_api_mini_project.db"]

    SchemaOut["📤 PostDisplay Schema
    (Serialize Response)"]

    User -->|POST /create| API

    API --> SchemaIn

    SchemaIn -->|Valid Data| Model

    Model -->|INSERT| DB

    DB -->|Stored Record| Model

    Model --> SchemaOut

    SchemaOut -->|JSON Response| User
```

---

حالا بیایم همین فرآیند رو با یک مثال واقعی ببینیم.

کاربر این درخواست رو میفرسته:

```json
{
  "title": "Learning FastAPI",
  "content": "FastAPI is awesome",
  "creator": "Javad",
  "image_URL": "image.jpg"
}
```

دیاگرام:

```mermaid
sequenceDiagram

    participant U as User
    participant F as FastAPI
    participant S as PostBase
    participant M as DBPost
    participant D as SQLite
    participant O as PostDisplay

    U->>F: POST /posts

    F->>S: Validate Request

    S-->>F: Valid Data

    F->>M: Create DBPost Object

    M->>D: INSERT INTO posts

    D-->>M: New Record (id=1)

    M-->>F: DBPost Object

    F->>O: Convert ORM Object

    O-->>F: JSON Response

    F-->>U: Return Post Data
```

---

و اینم دیاگرام وابستگی فایل‌ها:

```mermaid
flowchart LR

    Database["database.py"]

    Base["Base"]

    Model["models.py
    DBPost"]

    SQLite["SQLite DB"]

    Schema["schemas.py
    PostBase
    PostDisplay"]

    FastAPI["main.py"]

    Database --> Base

    Base --> Model

    Model --> SQLite

    FastAPI --> Schema

    FastAPI --> Model

    FastAPI --> Database
```

---

اگر بخوام خیلی ساده و ذهنی برات تصویرش کنم:

```text
User
 │
 ▼
PostBase
(بررسی صحت داده)
 │
 ▼
DBPost
(تبدیل به مدل دیتابیس)
 │
 ▼
SQLite
(ذخیره)
 │
 ▼
DBPost
(خواندن رکورد)
 │
 ▼
PostDisplay
(تبدیل به JSON)
 │
 ▼
User
```
---
# after adding database.db_post.py

```mermaid
flowchart TD

A[👤 User Request] --> B[🚀 FastAPI Endpoint - main.py]

B --> C[📦 Pydantic Schema Validation - schemas.py]

C -->|valid data| D[⚙️ Business Logic / CRUD Layer - db_post.py]

D --> E[🗄️ SQLAlchemy Model - models.py]

E --> F[💾 SQLite Database - blogs_api_mini_project.db]

F --> E

E --> G[📤 ORM Object Returned]

G --> H[📤 Response Schema - PostDisplay]

H --> I[📨 JSON Response to User]
```

---

