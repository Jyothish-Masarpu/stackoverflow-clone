# User Stories – Stack Overflow Clone

* As a visitor, I should be able to (henceforth ISBAT) see all questions.
* As a visitor, ISBAT open a question to view its details, tags, answers, and comments.
* As a visitor, ISBAT register a new account. (Sign Up)
* As a registered user, ISBAT log in and log out of my account. (Authentication)
* As a visitor, ISBAT see an error page if I enter a wrong URL or try to view a question that does not exist. (Error Handling)
* As a logged-in user, ISBAT post a new question with a title, description, and tags.
* As a question author, ISBAT update my own question. (Authorization)
* As a question author, ISBAT delete my own question. (Authorization)
* As a logged-in user, ISBAT post an answer to a question.
* As an answer author, ISBAT update or delete my own answer. (Authorization)
* As a question author, ISBAT mark one answer as the accepted answer. (Authorization)
* As a logged-in user, ISBAT upvote or downvote a question or an answer (only one active vote per item, with the option to change or remove my vote). (Voting)
* As a logged-in user, ISBAT add a comment on a question or an answer.
* As a logged-in user, ISBAT reply to an existing comment or reply up to 3 levels deep. (Threaded Comments)
* As a comment author, ISBAT edit or delete my own comment. (Authorization)
* As a logged-in user, ISBAT follow or unfollow other users. (Following)
* As a visitor, ISBAT view a user's profile to see their questions, answers, and follower/following counts.

### Bonus
* As a visitor, ISBAT search questions by any text or tag. (Full-Text Search using Elasticsearch)
* As a logged-in user, ISBAT export a question and its answers as a `.txt` file. (Use Celery for background jobs)
