# ER Diagram – Stack Overflow Clone

## 1. Overview

The ER diagram represents the database structure of our Stack Overflow Clone. It shows how users, questions, answers, comments, votes, tags, and follows are connected.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ QUESTION : asks
    USER ||--o{ ANSWER : writes
    USER ||--o{ COMMENT : posts
    USER ||--o{ VOTE : casts
    USER ||--o{ FOLLOW : follows
    USER ||--o{ FOLLOW : followed_by

    QUESTION ||--o{ ANSWER : has
    QUESTION |o--o| ANSWER : accepts
    QUESTION ||--o{ QUESTION_TAG : has
    TAG ||--o{ QUESTION_TAG : used_in

    QUESTION |o--o{ COMMENT : has
    ANSWER |o--o{ COMMENT : has
    COMMENT |o--o{ COMMENT : replies_to

    QUESTION |o--o{ VOTE : receives
    ANSWER |o--o{ VOTE : receives

    USER {
        int id PK
        string username UK
        string email UK
        datetime date_joined
    }

    QUESTION {
        int id PK
        int user_id FK
        int accepted_answer_id FK,UK "nullable"
        string title
        text body
        datetime created_at
        datetime updated_at
    }

    ANSWER {
        int id PK
        int question_id FK
        int user_id FK
        text body
        datetime created_at
        datetime updated_at
    }

    TAG {
        int id PK
        string name UK
    }

    QUESTION_TAG {
        int id PK
        int question_id FK
        int tag_id FK
    }

    COMMENT {
        int id PK
        int user_id FK
        int question_id FK "nullable"
        int answer_id FK "nullable"
        int parent_comment_id FK "nullable"
        text content
        datetime created_at
        datetime updated_at
    }

    VOTE {
        int id PK
        int user_id FK
        int question_id FK "nullable"
        int answer_id FK "nullable"
        int value "+1 upvote, -1 downvote"
        datetime created_at
    }

    FOLLOW {
        int id PK
        int follower_id FK
        int following_id FK
        datetime created_at
    }
```

## 3. Entities

| Entity | Purpose |
|---|---|
| USER | Stores registered user information. |
| QUESTION | Stores questions posted by users. |
| ANSWER | Stores answers submitted to questions. |
| TAG | Stores tags used to categorize questions. |
| QUESTION_TAG | Connects questions and tags through a many-to-many relationship. |
| COMMENT | Stores comments on questions and answers, including threaded replies. |
| VOTE | Stores upvotes and downvotes on questions and answers. |
| FOLLOW | Stores relationships between users who follow each other. |

## 4. Relationships

- **USER – QUESTION:** One user can post multiple questions.
- **USER – ANSWER:** One user can write multiple answers.
- **QUESTION – ANSWER:** One question can have multiple answers and one accepted answer.
- **QUESTION – TAG:** Many-to-many relationship implemented using QUESTION_TAG.
- **USER – COMMENT:** One user can write multiple comments.
- **QUESTION / ANSWER – COMMENT:** Questions and answers can have multiple comments.
- **COMMENT – COMMENT:** A comment can have multiple replies through a self-referencing relationship.
- **USER – VOTE:** One user can vote on multiple questions and answers.
- **USER – FOLLOW:** Users can follow multiple users and have multiple followers.

## 5. Important Constraints

- A question can have only one accepted answer, and the accepted answer must belong to that question.
- A question-tag combination must be unique.
- A vote must belong to either a question or an answer, not both.
- A user can have only one active vote per question or answer.
- Vote value must be `1` (upvote) or `-1` (downvote).
- A comment must belong to either a question or an answer, not both.
- Threaded comments are limited to three levels.
- A user cannot follow themselves or follow the same user more than once.

**Note:** Django's built-in User model will be used for authentication. The application will enforce ownership permissions and additional validation rules.

---

**Conclusion:** This database design supports the core features of the Stack Overflow Clone, including authentication, question and answer management, voting, threaded comments, and following users.
