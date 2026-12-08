
# YATRA – AI-Powered Travel Booking Platform

## 1. Project Overview

Yatra is an AI-powered travel booking platform designed to simplify the complete travel planning and booking experience.

Users can search and book flights, hotels, and tourist activities through a single platform. The application also includes an intelligent AI travel assistant that can understand user requests, recommend travel options, manage bookings, and create personalized travel itineraries.

Unlike traditional travel booking applications, Yatra allows users to perform most operations through natural language conversations with its AI assistant.

### Project Objectives

1. Provide a platform for flight, hotel, and activity bookings.
2. Allow users to manage their reservations.
3. Integrate an AI-powered travel assistant.
4. Enable conversational booking through AI tools.
5. Generate personalized travel itineraries.
6. Implement a multi-agent architecture for complex travel planning.
7. Provide secure, reliable, and tested backend services.

---

## 2. Application Modules

### Module A: Travel Booking Application

#### 1. Flight Booking
- Search flights by source and destination.
- Select departure dates.
- Choose the number of travellers.
- View flight prices and availability.
- Book and cancel flights.

#### 2. Hotel Booking
- Search hotels by city.
- Filter hotels by price and rating.
- View hotel details and room types.
- Check room availability.
- Book and cancel hotel rooms.

#### 3. Activities Booking
- Search tourist attractions and activities.
- Filter activities by category.
- View prices and available slots.
- Book activities.
- Cancel reservations.

#### 4. Payment Management
- Fake payment gateway.
- Payment success and failure handling.
- Booking confirmation.
- Payment history.
- Downloadable booking receipts.

#### 5. User Dashboard
- User registration and login.
- View personal bookings.
- Modify reservations.
- Cancel bookings.
- View payment history and receipts.

### Module B: Yatra AI Assistant

The Yatra AI Assistant is the main intelligent component of the application.

It will allow users to perform travel-related operations through natural language conversations.

#### AI Assistant Features

1. **Travel Search:** Find flights, hotels, and activities based on user requirements.
2. **Booking Assistant:** Book selected travel options after user confirmation.
3. **Booking Management:** Display, modify, and cancel existing bookings.
4. **User Memory:** Remember user preferences and travel interests.
5. **Policy Assistant:** Answer questions using travel policy documents through RAG.
6. **Trip Planner:** Generate personalized day-by-day travel itineraries.
7. **Plan Evaluator:** Evaluate travel plans based on budget, timing, and user preferences.
8. **Multi-Agent System:** Delegate tasks to specialized AI agents for flight, hotel, and activity searches.

#### Example Conversation

User: I want to visit Goa for 3 days with two people. My budget is ₹25,000.

Yatra Assistant:
- Searches available flights.
- Finds suitable hotels.
- Recommends activities.
- Calculates the total estimated cost.
- Creates a three-day itinerary.
- Checks whether the itinerary fits the budget.
- Presents the final plan for user approval.

The AI assistant will use the same backend APIs as the website. It will not bypass booking rules, payment validation, or user permissions.

---

## 3. Application Screens

The frontend will be developed using HTML, CSS, and JavaScript.

1. **Home Page:** Search flights, hotels, and activities.
2. **Login Page:** User authentication.
3. **Signup Page:** New user registration.
4. **Flight Search:** Flight search and results.
5. **Hotel Search:** Hotel search and results.
6. **Activities Page:** Search tourist activities.
7. **Booking Page:** Booking details and confirmation.
8. **Payment Page:** Fake payment processing.
9. **My Bookings:** View, modify, and cancel reservations.
10. **Receipt Page:** Display booking and payment receipts.
11. **AI Chat Page:** Interact with the Yatra AI Assistant.

---

## 4. Database Design

The application will use SQLite as its database and SQLAlchemy as its ORM.

### Database Tables

| Table | Description |
|---|---|
| users | Stores user account details |
| flights | Stores flight information |
| hotels | Stores hotel information |
| rooms | Stores hotel room types and availability |
| activities | Stores tourist activities |
| bookings | Stores user reservations |
| payments | Stores payment information |
| preferences | Stores user travel preferences |

### Important Database Relationships

- One user can have multiple bookings.
- Every booking belongs to one user.
- A booking can have associated payment records.
- One hotel can have multiple room types.
- One user can have multiple saved preferences.
- Each booking references a flight, hotel, or activity.

---

## 5. API Endpoint Design

The backend will use REST APIs developed with FastAPI.

### Authentication APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /auth/signup | Register a user |
| POST | /auth/login | Authenticate a user |
| GET | /me | Get logged-in user details |

### Flight APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /flights | Search flights |
| GET | /flights/{id} | Get flight details |

### Hotel APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /hotels | Search hotels |
| GET | /hotels/{id} | Get hotel details |
| GET | /hotels/{id}/rooms | Get available rooms |

### Activities APIs

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /activities | Search activities |
| GET | /activities/{id} | Get activity details |

### Booking APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /bookings | Create a booking |
| GET | /bookings | View personal bookings |
| GET | /bookings/{id} | Get booking details |
| PATCH | /bookings/{id} | Modify a booking |
| POST | /bookings/{id}/cancel | Cancel a booking |
| GET | /bookings/{id}/receipt | Generate a receipt |

### Payment APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /payments | Process fake payment |
| GET | /payments/{id} | Get payment details |

### AI Assistant APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /chat | Send messages to AI |
| GET | /chat/history | Retrieve chat history |

---

## 6. Technology Stack

### Backend
- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic
- Pydantic Settings

### Frontend
- HTML5
- CSS3
- JavaScript
- Fetch API

### Database
- SQLite
- SQLAlchemy

### Authentication and Security
- JWT
- Argon2 password hashing

### Generative AI and Agent Framework
- Gemini API or Groq API
- LangChain
- LangGraph

### RAG and Vector Search
- ChromaDB
- Sentence Embeddings
- BM25
- Hybrid Search

### Testing and Code Quality
- Pytest
- HTTPX
- Ruff

### Deployment and Version Control
- Docker
- Docker Compose
- Git
- GitHub

---

## 7. Project Folder Structure

```text
yatra-app/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── db.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   │
│   ├── routers/
│   │   ├── flights.py
│   │   ├── hotels.py
│   │   ├── activities.py
│   │   ├── bookings.py
│   │   └── payments.py
│   │
│   ├── services/
│   │   ├── booking_service.py
│   │   └── pricing_service.py
│   │
│   ├── assistant/
│   │   ├── tools.py
│   │   ├── graph.py
│   │   ├── prompts.py
│   │   ├── rag.py
│   │   ├── planner.py
│   │   └── agents.py
│   │
│   └── seed_data/
│
├── frontend/
│   ├── index.html
│   ├── search.html
│   ├── bookings.html
│   ├── login.html
│   ├── chat.js
│   ├── app.js
│   └── style.css
│
├── docs/
│   ├── cancellation.md
│   ├── refund.md
│   ├── baggage.md
│   └── faq.md
│
├── tests/
│
├── .env
├── .env.sample
├── .gitignore
├── requirements.txt
├── README.md
├── PROJECT_PLAN.md
├── Dockerfile
├── docker-compose.yml
└── .dockerignore
```

---

## 8. Sample Travel Inventory

The application will use locally created sample data instead of real airline or hotel APIs.

| Category | Initial Data |
|---|---:|
| Flights | 15 |
| Hotels | 12 |
| Activities | 15 |
| Cities | 4–5 |

### Sample Cities
- Delhi
- Mumbai
- Goa
- Jaipur
- Bangalore

Each inventory record will contain relevant information such as price, availability, location, and category.

The data will initially be stored in JSON files and imported into SQLite using a seed script.

---

## 9. AI Assistant Architecture

The AI assistant will be developed in multiple stages.

### Stage 1: Basic Chatbot
- Integrate an LLM.
- Create a system prompt.
- Maintain conversation history.
- Handle model errors and timeouts.

### Stage 2: Tool Calling
- Create tools for flight, hotel, and activity searches.
- Create tools for booking management.
- Connect tools to existing backend APIs.
- Use LangGraph to manage the model-tool interaction loop.

### Stage 3: Memory
- Store user preferences.
- Retrieve preferences during travel searches.
- Maintain relevant conversation context.

### Stage 4: RAG Integration
- Create travel policy documents.
- Split documents into smaller chunks.
- Generate embeddings.
- Store embeddings in ChromaDB.
- Retrieve relevant documents.
- Generate answers with supporting sources.

### Stage 5: Intelligent Trip Planner
- Collect travel requirements.
- Search actual available inventory.
- Generate day-by-day itineraries.
- Calculate prices and timings using Python.
- Evaluate plans using a critic.
- Refine plans when necessary.
- Allow users to book approved itineraries.

### Stage 6: Multi-Agent Architecture

The system will use a manager-worker architecture.

**Manager Agent**
- Understands the user's request.
- Delegates tasks to specialized agents.
- Combines their results.
- Returns the final response.

**Flight Agent**
- Searches available flights.
- Compares prices and schedules.

**Hotel Agent**
- Finds suitable hotels.
- Compares room prices and availability.

**Activities Agent**
- Searches tourist attractions.
- Recommends activities.

**Critic Agent**
- Evaluates the final itinerary.
- Checks budget, travel timing, and user preferences.
- Suggests corrections.

LangGraph will coordinate the agents and their shared workflow.

---

## 10. Security Requirements

Security will be implemented throughout development.

1. Passwords must be securely hashed.
2. API keys must be stored in `.env`.
3. `.env` must never be uploaded to GitHub.
4. Protected APIs must require authentication.
5. Users must only access their own bookings.
6. Booking prices must be calculated by the backend.
7. AI tools must follow the same authorization rules as the website.
8. Booking, payment, and cancellation actions must require appropriate validation.
9. Sensitive information must not be exposed in logs.
10. User confirmation must be required before important booking actions.

---

## 11. Development Roadmap

| Phase | Milestone | Expected Outcome |
|---|---|---|
| Setup | A0 | Project setup and planning |
| Booking App | A1 | Flight, hotel, and activity search |
| Accounts | A2 | User registration and login |
| Bookings | A3 | Complete booking CRUD |
| Payments | A4 | Fake payments and receipts |
| Testing | A5 | Reliable and tested application |
| AI Assistant | B1 | Basic conversational chatbot |
| Tool Calling | B2 | AI can retrieve real bookings |
| Chat Search | B3 | Search travel options through chat |
| Chat Booking | B4 | Booking, modification, and cancellation through chat |
| Memory | B5 | Persistent user preferences |
| RAG | B6 | Policy question answering |
| Trip Planner | B7 | Intelligent trip planning and evaluation |
| Evaluation | B8 | Measure assistant quality and performance |
| Multi-Agent | B9 | Collaborative AI agents |
| Containerization | S1 | Dockerized application |
| Deployment | S2 | CI/CD and public deployment |

---

## 12. Testing Strategy

The application will be tested at different levels.

### Backend Testing
- User registration and login.
- Flight, hotel, and activity searches.
- Booking creation and modification.
- Payment success and failure.
- Booking cancellation.
- Authorization and access control.

### AI Testing
- Correct tool selection.
- Accurate booking information.
- Proper handling of incomplete requests.
- Policy answers grounded in documents.
- Prompt injection resistance.
- Trip planning accuracy.
- Multi-agent task completion.

### Tools
- Pytest
- FastAPI TestClient
- LangSmith or custom tracing

---

## 13. Expected Final Outcome

At the end of development, Yatra will be a complete AI-powered travel booking platform featuring:

1. Functional frontend and backend.
2. Secure user authentication.
3. Flight, hotel, and activity search.
4. Complete booking and payment workflows.
5. AI-powered conversational booking.
6. Persistent user preferences.
7. RAG-based travel policy assistant.
8. Intelligent trip planning with self-evaluation.
9. Multi-agent travel planning architecture.
10. Automated testing and deployment.

The final objective is to build a working Agentic AI product that combines full-stack development, backend engineering, LLM integration, RAG, tool calling, LangGraph workflows, and multi-agent collaboration.
