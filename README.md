# FreshCart — Grocery Buying App & Real-Time Cloud Inventory System

> **Academic Project Submission for Database Management System (DBMS)**  
> **Institute**: [Ahmedabad Institute of Technology (AIT), Ahmedabad](https://www.aitindia.in/)  
> **Affiliation**: Gujarat Technological University (GTU)  
> **Department**: Department of Computer Engineering  
> **Academic Year**: 2026-2027  

---

## 👥 Project Team & Designated Roles

| Student Name | Enrollment No. | Designated Role | GitHub Profile |
| :--- | :--- | :--- | :--- |
| **Patel Daksh** *(Team Lead)* | `260023107059` | **Full Stack** (Architecture, ViewModels, Compose UI, Cloud DB, CI/CD) | [@Daksh159357](https://github.com/Daksh159357) |
| **Vala Maulik** | `2600231522012` | **Frontend / Backend** (Jetpack Compose UI, Database Schema, State Collection) | [@valawmeet-ctrl](https://github.com/valawmeet-ctrl) |
| **Mori Dharmarajsinh K.** | `260023146006` | **Report Making & QA** (Comprehensive Documentation, Testing Matrix, Accessibility) | [@moridharmaraj19-del](https://github.com/moridharmaraj19-del) |

---

## 📄 Academic Project Reports

The official, publication-quality DBMS academic project reports submitted to Ahmedabad Institute of Technology are available directly in this repository:

- 📕 **Download Project Report (PDF)**: [`docs/report/FreshCart_DBMS_Project_Report_AIT.pdf`](docs/report/FreshCart_DBMS_Project_Report_AIT.pdf) *(21 pages, formal GTU/AIT layout, Certificate, ER Diagrams, Testing Matrix)*
- 📘 **Download Project Report (DOCX)**: [`docs/report/FreshCart_DBMS_Project_Report_AIT.docx`](docs/report/FreshCart_DBMS_Project_Report_AIT.docx)

---

## 🏗️ System & Database Architecture

FreshCart is built using Modern Android Development (MAD) practices and Google's recommended MVVM Clean Architecture. It delivers sub-second bidirectional synchronization between shoppers and store managers.

### 1. System Architecture
![System Architecture](docs/report_assets/architecture_diagram.png)

### 2. Entity-Relationship (ER) Schema
![ER Diagram](docs/report_assets/er_diagram.png)

### 3. Level 1 Data Flow Diagram (DFD)
![DFD Diagram](docs/report_assets/dfd_diagram.png)

---

## ✨ Key Technical Highlights

1. **Dual Entry Model**:
   - **Customer Entry**: Instant one-tap access provisioned through anonymous sessions (no registration barriers).
   - **Admin Console**: Secure credential-authenticated access for inventory management, restock alerts, and order pipeline dispatch.
2. **Indian Rupee (₹) Currency Localization**:
   - Strict Indian number grouping (Lakhs & Crores, e.g. `₹1,499`, `₹1,25,000`, `₹10,00,000`).
   - Clean whole-rupee display (`₹100`, not `₹100.00`) and preserved paise (`₹99.50`).
3. **WCAG 2.1 AA Accessibility & Contrast**:
   - 16.5:1 text-to-surface contrast ratio, completely eliminating dark-theme white-on-white text collision defects.
4. **Automated CI/CD DevOps**:
   - Zero local build dependencies. 100% cloud compilation, test execution, and APK generation via GitHub Actions (`v1.0.0`, `v1.0.1`, `v1.0.2`).

---

## 🗄️ Remote Database Project & Collections

- **Database Engine**: Cloud NoSQL Realtime Database
- **Collections**:
  1. `/products`: Grocery catalog items (name, description, category, price in ₹, stock, image URL, low stock flags).
  2. `/categories`: Produce & grocery taxonomy (Fruits, Vegetables, Dairy, Bakery, Beverages, Snacks, Pantry).
  3. `/orders`: Customer orders (customer ID, items list, subtotal, grand total, delivery address, phone, timestamp, status).
  4. `/config`: Admin security credentials & store configuration.

---

## 🚀 Automated Cloud Build & Releases

- **GitHub Actions Workflow**: `.github/workflows/build-apk.yml`
- **Releases**:
  - [v1.0.2 — High Contrast & WCAG AA Edition](https://github.com/Daksh159357/FreshCart/releases/tag/v1.0.2)
  - [v1.0.1 — Indian Rupee (₹) Edition](https://github.com/Daksh159357/FreshCart/releases/tag/v1.0.1)
  - [v1.0.0 — Production Ready Edition](https://github.com/Daksh159357/FreshCart/releases/tag/v1.0.0)

---

*Submitted to Department of Computer Engineering, Ahmedabad Institute of Technology (AIT), Ahmedabad (https://www.aitindia.in/)*
