# Task Manager API

A **RESTful Task Manager API** built with **Django & Django REST Framework (DRF)**.  

Users can **register, log in, and manage tasks**. There are two roles:  

- **Admin**: Can manage all tasks.  
- **Normal User**: Can manage only their own tasks.

---

## **Features**

- JWT Authentication (login/register)  
- CRUD operations for tasks (`title`, `description`, `status`, `due_date`)  
- Pagination (default: 5 tasks per page)  
- Filtering:
  - By `status` (complete/incomplete)  
  - By `owner` (Admin only)  
- Search: by `title` or `description`  
- Sorting: by `due_date`  
- Role-based access control (Admin vs Normal User)

---

## **Installation**

### Clone the repository

```bash
git clone https://github.com/03Ashwini/task_manager-.git
cd task_manager-
