Piazza coursework log

Date: 8th November 2026

Work done:

- I created my pizza-coursework folder on my mac and opened it in VS code.
- I set up a Python virtual environment (using .venv/bin/activate etc).
- I set up a requirements.txt file to add the FastAPI and Uvicorn dependecies.
- I created the main.py file to create a welcome and health endpoint and tested them locally.
- I added a .gitignore file, initial README and development log file.

Decisions 

Used the steps outlined in Week 1's lab to create the inital app and ensure that I was able to create virtual environments and make sure my installed packages were working. Also, to start of small and not focus on thing's like including the database too early.

Problems

I had problems when trying to use the pip module to install packages. Bug was caused by a missmatch of python interpreataion which I fixed by deactivating my venv.

Sources and assistance

- Week 1 advanced cloud computing 
- Week 3 and 4 advanced cloud computing
- Assignment briefing 

GitHub Commit

Message: Initial set up of Piazza endpoints, dependencies, README, development log and gitignore files.

Link: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/acb45a49bd22bfce5502c1dcbfca3b76acff9583

Development entry 2 

Date: 15th November 2026

User registration and login

Today I focused on setting up user registration and login for my Piazza API, using the process outlined in the week 4 lab as a guide. It felt like a natural next step for the project since it would introduce required depenendecies such as SQLalchemy (sqlite) and fit's perfectly with the purpose of Piazza which is centered around users.

Firstly, I created a SQLite database using SQLAlchemy and added the User model outlined in Week 4 to store usernames, emails and hashed passwords. I also introduced Pydantic schemas so I could validate user details when they registered or logged in.

Within a routers folder I added registration and login endpoints, making sure that users couldn't register with an already existing email address. Logging in used password hashing and JWT functions also outlined in week 4, so that users can log in and receive an access token.

I used a profile endpoint to test/practise using JWT authentications.

Tests completed:

- Registering a new user.
- Trying to register a new user with an already existing email.
- Logging in using correct and incorrect passwords.
- Accessing the profile endpoint with and without a valid token.
- Checking is user information was stored in my database.

All tests passed and returned the expected status codes, which I took screenshots off.

Decisions

I created a routers folder because it was outlined in wek4 but also because Week 1 states it's better to have one to keep my code clean and group related endpoints. 

Problems

I didn't encounter any problems today.

References 

- Week 1 advanced cloud computing
- Week 3 advanced cloud computing
- Week 4 advanced cloud computing
- Google AI for helping with Git commands and pushing coursework files to my online repository

Github commit:

Message: Added user registration and JWT authentication

link: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/1891141aab136bb98c1f56b081c3bd9f8bc45942

Commit author timestamp: 2026-11-15T20:02:49Z

Development entry 3

Basic post model

Today I created a basic post model using the course model from week 3 as a guide and included an ID, author ID, title and body. Week 3 didn't cover foreign keys so I had to use the SQLalchemy documentation and google.

I added pydantic schemas for creating and returning post details.

I also created a post endpoint and reused my JWT authentication steps from day 3 to authorise and identify the user creating a post.

Tests completed:

- Used the docs page to test the creation of a page and got '201 created'

Problems

Had errors when trying to test post. Initally has “NameError: name 'current_user' is not defined” as I did not include this when defining my function. Also had NameError: name 'get_current_user' is not defined since I did not import this from security correctly. 

After sorting the above error codes I couldn't get authorisation to post even though I was able to log in and GET/profile/me returned status 200. This was because I mistakenly included 'Course' from week 3 in my db.add and db.refresh functions rather than posts.

References 
- Week 3 advanced cloud computing part 1-3
- Week 4  advanced cloud computing part 3
- https://docs.sqlalchemy.org/en/21/orm/basic_relationships.html

Github commit

Commit message: Add basic post creation for authenticated users

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/2e6e36b1ce1366b312d3b16fa21ac6915ca5a0f7

Author timestamp: 2026-11-17T03:01:05Z

Development entry 4

GET/Post, Get/Post/{posts_id} and automated testing

Today I continued on from where I left of with the Post model and added endpoints to retrieve all posts and retrieve a post by it's ID. I used Week 3 part of the ACC /course routes as a basis adapting the my posts endpoints, which I tested using docs and acheived the correct status codes. This was relatively easy to do compared to the next tasks.

I also started to set up some automated tests in the same flow as the course, where weekend activity 3 focused on API testing with pytest and week 4 homework 1 focused on testing the authentication API. I left other elements of Post alone e.g. topics which I will implement another day.

In line with the course content I first created an application.py file so tests can create their own database, I then setup the conftest.py file for use of temporary SQlite databases. The most challeneging parts about this was adapting the application.py file to meet the Piazza requirments, particulalry because the course code does not include routers.

For the test I started with the /health endpoint which passed. I then used adapted code for password hashing, registration, login and JWT authenication. Using previous homework code to include tests for invalid tokens, expired tokens, duplicate registartion and incorrect login details.

Testing

Running pytest with the health endpoint resulted in:

1 passed, 1 warning.

After a google search on how to display a warning (pytest -W always) I got this ".venv/lib/python3.15/site-packages/fastapi/testclient.py:1
  /Users/andybenson/Documents/Piazza-coursework/.venv/lib/python3.15/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead.
    from starlette.testclient import TestClient as TestClient  # noqa" which was fixed by updating the depreciated Starlette's TestClient to httpx

The final results using the authentication tests came back as:

12 passed in 0.51s

Problems and decisions

The major problem was adapting the application.py file. I initally included all the endpoints code from auth.py, posts.py, profile.py alongside the app.include_router(auth.router, prefix="/auth") etc, meaning I was doubling up on code. I pasted my code into Chatgpt and asked for help debugging in line with the AI use but not to give any code. With it's explanation I was able to refer back to the course content and see I only needed include_router() to access the code from here and included my .get("/") and .get("/health") endpoints. 

When updating main I didn't replace the previous code with just the application creation code so my main.py was creating the API twice, which I rectified. 

The only problem I had with conftest.py was a spelling mistake 'contest.py'.

Using the logic from the course I used a temporary SQLite database so test would not interfer with users and posts in my normal databse.

Refrences and assitance 

University teaching materials

Week 1 – FastAPI routes

Week 3 – SQLAlchemy models, database sessions, queries and Pydantic

Week 4 – Registration, password hashing and JWT authentication

External learning resources

KodeKloud, Python API Development with FastAPI — Get Post By ID (SQLAlchemy)

KodeKloud — FastAPI TestClient

KodeKloud — Setup Test Database

KodeKloud — Setup Test Database With Fixtures

AI assistance

I used ChatGPT to help understand the relationship between the application factory, database dependencies and pytest fixtures, and to help debug my code.

Github commit

Commit message: Added post retrieval and initial automated authentication tests

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/b6d91281041b682cb961433dd4c49a28ee23b854

Author time stamp: 2026-11-17T16:50:26Z

Development entry 5

Date: 24th November

Adding timestamps and expiry validation to Posts

Today I continued developing the Post model by adding creation and expiry timestamps. The aim was to record when a post was created and allow users to set a future expiry time. I used the KodeKloud SQLAlchemy Created At Table tutorial as a basis for adding timestamps to my existing model and adapted the examples to fit Piazza.

I then updated my Pydantic schemas to include created_at and expires_at in the Post response and to require an expiry time when creating a post. I found that using datetime on its own wasn't enough to meet the coursework requirements, as the expiry time also needed to include timezone information and be in the future.

I looked through the Pydantic documentation and examples of date validation online. I decided to use AwareDatetime to require timezone information and field_validator to check that the expiry time was in the future. I also used the validator to convert accepted timestamps to UTC.

I tested the changes using the FastAPI docs and was eventually able to create a post successfully with both timestamps included in the response.

Testing

When I first tried creating a post after changing the model, I received a SQLite error:

sqlite3.OperationalError: table posts has no column named expires_at

This happened because I had added the new field to the SQLAlchemy model, but the existing SQLite database still had the old table structure. I recreated my local development database by deleting my exisiting auth.db file. 

After recreating the database, I tried creating a post again but received:

409 Conflict — Post code already exists

I investigated the error and found that my post creation route was not passing the new expiry value into the SQLAlchemy Post object. I updated the route to include expires_at, which resolved the problem.

I then successfully created a post and received a response containing the post ID, author ID, title, body, creation timestamp and expiry timestamp.

The timestamps initially appeared without timezone information, so I looked into how SQLite handles datetime values. I added a validator to the Post response schema to return the stored UTC timestamps with timezone information. I tested this through the API docs and confirmed that it worked.

Problems and decisions

The first problem I had was when I tried to create a post after adding the timestamps. I got an error saying the posts table had no column called expires_at. I hadn't realised that changing the model wouldn't automatically update the existing SQLite database. After looking into this I found that create_all() only creates tables that don't exist, so I deleted my local database and recreated it by deleting my auth.db file and reloading uvicorn/

After fixing this I then got a 409 Conflict error saying "Post code already exists". I realised I still had some error handling left over from adapting the Week 3 Courses API. The actual problem was that I hadn't included expires_at when creating the Post object in my router. Once I added this I was able to create posts again.

The next issue was with the timezone. Even though I was using AwareDatetime and a validator to convert the expiry time to UTC, the timestamps were still being returned without timezone information. I looked at a few different ways of fixing this and decided to add another validator to PostResponse.

I tested this through the FastAPI docs and the timestamps were now being returned with UTC timezone information.

References and assistance

University teaching materials

Week 3 – SQLAlchemy models, database sessions and Pydantic validation

Week 4 – Authentication and protected API routes

Piazza coursework specification – Post timestamps, expiry validation and UTC requirements

External learning resources

KodeKloud, Python API Development with FastAPI — SQLAlchemy Created At Table
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Databases-with-Python/Sqlalchemy-Created-At-Table/page

Pydantic — Validators
https://pydantic.dev/docs/validation/latest/concepts/validators/

Pydantic — Datetime Types
https://pydantic.dev/docs/validation/2.0/usage/types/datetime/

DesarrolloLibre — Authentication Through Tokens in FastAPI Using SQLAlchemy
https://www.desarrollolibre.net/blog/python/authentication-through-tokens-in-fastapi-using-sqlalchemy

Stack Overflow — Python Pydantic Validate Dates
https://stackoverflow.com/questions/65658226/python-pydantic-validate-dates

AI assistance

I used ChatGPT to help debug the errors I encountered when adding timestamps to my Post model, particularly the SQLite missing column error and the 409 Conflict response.

I also used it to find resources on Pydantic datetime validation and to understand different ways of handling UTC timestamps.

GitHub commit

Commit message: Added post timestamps and expiry validation

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/e91041c226079c58866e55436ca05f4e1e94eb98

Author timestamp: 2026-11-24T21:49:18Z

Development entry 6

28th November

Adding reactions and counts to posts

Today I added likes and dislikes to posts. I made use of the KodeKloud votes with SQLaclhemy and votes routes tutorials as a basis, alongside a VSkills tutorial on creating a table for post likes. I adapted the examples for Piazza as the tutorials weren't fully relevant and focused on liking and unliking rather than liking and disliking.

I started by adding a reaction model to my models.py folder using user_id and post_id as foreign keys. KodeKloud had the examples of using both as a composite primary key so a user can only have one reaction per post, I also added a value field to record if a reaction was a like or dislike, alongside a relationship between user, post and reactions.

I used pydantic schema to validate reactions and added an endpoint to see if a reaction already exists. 

I also worked on returning the number of likes and disklikes wehn retireving a post using KodeKloud Joins SQLAlchemyand Get one post join tutorials as a basis for func.count(), joins and group_by() for counting votes for each post.

Testing

I used FastAPI docs to test the reaction endpoint. I tested whether an author could like their own post and if repeating an action would leave the count unchanged which all passed.

Problems and decisions

My main challenges were adapting and understanign the vote examples from KodeKloud. Vote directions were used to like and unlike where I need to like and dislike. I also needed to workout how to count likes and dislikes. Kodekloud used joins to count votes in total but I needed different reactions separately, Which I found using the SQLalchemy documentation.

I initally got this error when I updated my GEt endpoints:

AttributeError: module 'schemas' has no attribute 'PostWithReactions'

This was because the GET endpoints were referencing the new response schema before I had added it to schemas.py.

References and assitance

University teaching materials

Week 3 – SQLAlchemy models, queries, relationships and Pydantic validation

Week 4 – JWT authentication and protected routes

Piazza coursework specification – Reactions, validation and post retrieval requirements

External learning resources

KodeKloud – Votes With SQLAlchemy
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Advanced-FastAPI/Votes-With-Sqlalchemy/page

KodeKloud – Votes Route
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Advanced-FastAPI/Votes-Route/page

KodeKloud – Joins SQLAlchemy
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Advanced-FastAPI/Joins-Sqlalchemy/page

KodeKloud – Get One Post Join
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Advanced-FastAPI/Get-One-Post-Join/page

VSkills – Creating a Table for Post Likes
https://www.vskills.in/certification/tutorial/creating-a-table-for-post-likes/

SQLAlchemy – Using SELECT Statements
https://docs.sqlalchemy.org/en/20/tutorial/data_select.html

AI assistance

I used ChatGPT to help understand the KodeKloud voting examples and to debug my code when necessary.

I also used ChatGPT to help understand the PostWithReactions error and to plan the tests for the new endpoints.

Development entry 7

6th December
Adding topics and comments

Today I continued working on Piazza by adding Topics and Comments to posts. I found this more difficult than the previous tasks as I had to understand how the different tables linked together.

I used the OneUptime SQLAlchemy tutorial and the SQLAlchemy documentation to create the Topic model and the post_topics association table. I then updated my schemas and POST endpoint, which I tested using the FastAPI docs.

I then worked on filtering posts by topic using the KodeKloud Query Parameters tutorial. This was more difficult because I had already changed my GET endpoint to include the likes and dislikes counts.

After this I added the Comment model, schemas and POST endpoint, using the OneUptime example as a basis.

Testing

 tested creating a post with multiple topics in the FastAPI docs, which worked.

 I also tested adding comments to posts.

 Problems and decisions

The main problem was understanding the many-to-many relationship between Posts and Topics. I had to go over the examples and had them explained a few times before I understood how the association table worked.

I also had trouble following the code for topic filtering because my GET query was structured differently. so I had to change the query to allow the topic filter to be added before retrieving the results.

References and assistance

University teaching materials

Week 3 – SQLAlchemy models, relationships and Pydantic

Week 4 – JWT authentication

External resources

OneUptime – Python SQLAlchemy ORM
https://oneuptime.com/blog/post/2026-02-02-python-sqlalchemy-orm/view

SQLAlchemy – Basic Relationship Patterns
https://docs.sqlalchemy.org/en/20/orm/basic_relationships.html

KodeKloud – Query Parameters
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Advanced-FastAPI/Query-Parameters/page

AI assistance

I used ChatGPT to help understand the relationships between the models and debug my adapted code based on the tutorial examples.

Github commit

Commit message: Add topics and comments to posts

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/6423932f13284c875faebb1e2d4c595fc6d40b10

Author timestamp: 2026-12-06T13:41:45Z

Development Entry 8 

Live and expired status and filtering

I worked on adding live and expired filtering to Piazza, following the requirments of posts being able to change status based on their UTC value. I included a function to compare a posts expiry time with the current time. 

I also worked on ensuring you could filter posts by topic and their status. 

Testing

I tested being able to create paosts and have an automatic status include and also filtering by live and expired posts. I plan to work on automated tests once my implementation has been finsihed fully. 

Problems and decisions

Similarly to previous entires the hardest part was understanding and adapting new concepts. I had to debug errors with the position of my expiry checks since it was working when put after my reaction code/logic which meant I had to put it first before a reaction was actually accepted. Alongside this I had to check how a computed field for pydantic worked.

References and assistance

University teaching materials

Week 3 – SQLAlchemy models and Pydantic

Week 4 – FastAPI routes and authentication

External resources

Pydantic – Computed Fields
https://docs.pydantic.dev/latest/concepts/fields/#the-computed_field-decorator

FastAPI – Query Parameters
https://fastapi.tiangolo.com/tutorial/query-params/

KodeKloud – Query Parameters
https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Advanced-FastAPI/Query-Parameters/page

SQLAlchemy – SQLite Documentation
https://docs.sqlalchemy.org/en/20/dialects/sqlite.html

AI assistance

I used ChatGPT to help understand computed fields, UTC datetime comparisons and debug changes to my existing endpoints as well as new code for expiry checks, filtering and unit tests.

GitHub commit

Commit message: Added live expired status and post filtering

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/2746f25fa34b04855fbbb963c7b47c063b251c54

Commit timestamp: 2026-12-07T21:46:49Z

Development entry 9

Continuing with testing

Having pretty much completed the implementation for PIazza, I returned to automated testing that I had left back during development entry 4 a few weeks ago. Reading through the tests required that I hadn't done yet and also The KodeKloud tutorials demonstrated how pytest fixtures could be used to create test users, authenticated clients and test posts. through the KodeKloud content fixture would be needed to be able to create and register users without repetition for my intended test files.

Searching on Google I was able to find a similar type of format from RianAcademy's Fast API testing tutorial which showed how to create a reuable function that returns an authenticated user. Hwoever, this needed adaptions for generating a new email adress, checking my HTTP response etc.

I also created a reusable post creation function. Unlike the KodeKloud examples, my application requires topics and a future expiry timestamp.

Testing posts

I used KodeKloud's Get All Posts Test and Test Create Post tutorials as the main references for developing test_post.py adapting the examples to register Olga, Nick and Mary, create their Tech posts and retrieve them using the topic filter alongside other required testing. Pytest with Eric tutorial provided additional examples of testing CRUD operations and checking HTTP response codes.

Testing comments

KodeKloud tutorials did not directly feature testing for comments, I adapted the Test Create Post example because both operations involve sending an authenticated Post request containing JSON data. I also used KodeKloud Test Voting tutorial as a reference for setting up reactions.

Problems and solutions

Registering and authenticating users separately in every test would have resulted in considerable repeated code. using KodeKloud's database fixture tutorials and Rian`academy, I adapted the reusable setup approach into helper functions that could accept different usernames and topics

I had issues with my test for health topics and missing posts. For health the test correctly returned 200 when filtering but I had a duplicate assertion which was expecitng 422 which caused a contradiciton.

For missing posts I used /posts/xxaksk instead of an interger which returned a 422 rahter than the expcted 404 but after chaing it to a post ID I knew i didn't have the test passed.

Testing results

23 passed in 1.79s

Development decisions and limitations

Automated testing is relatively simple and I focused on the main functionality rather than extensive test to allow time for Docker,VM deployment and Kubernetes.

Research references

KodeKloud – Setup Test Database With Fixtures: https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Testing/Setup-Test-Database-With-Fixtures/page

KodeKloud – Get All Posts Test: https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Testing/Get-All-Posts-Test/page

KodeKloud – Test Create Post: https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Testing/Test-Create-Post/page

KodeKloud – Test Voting: https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Testing/Test-Voting/page

KodeKloud – Create Destroy Database After Each Test: https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Testing/Create-Destroy-Database-After-Each-Test/page

Pytest with Eric – FastAPI CRUD Testing: https://pytest-with-eric.com/pytest-advanced/pytest-fastapi-testing/

FastAPI – Testing: https://fastapi.tiangolo.com/tutorial/testing/

Python datetime documentation: https://docs.python.org/3/library/datetime.html

SQLAlchemy – Session Basics: https://docs.sqlalchemy.org/en/20/orm/session_basics.html

RianAcademy – What and how to test in an API: https://rianacademy.com/en/python/course/backend-fastapi/what-to-test-in-api

FastAPI FullAuth – Authentication helpers: https://mdfarhankc.github.io/fastapi-fullauth/testing/#authentication-helpers

KodeKloud – Setup Test Database With Fixtures: https://notes.kodekloud.com/docs/Python-API-Development-with-FastAPI/Testing/Setup-Test-Database-With-Fixtures/page

AI assistance

I used ChatGPT to help with understanding reusable helper functions, authentication headers, expiry timestamps, debugging code.

GitHub commit

Commit message: Added post, comments and reaction tests

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/01f3153b3348a26db2e5ebd134b96ba61d338fac

Commit timestamp: 2026-12-10T17:57:40Z

Development entry 10

Docker containerisation and VM deployment

Work completed

Following on from testing I followed the Week 6 Docker tutorials and adapted them for Piazza. I created the necessary Dockerfile and .dockerignore files and ran the app through google cloud. 

I tested the API through the VM external IP, created and retrieved posts, removed and replaced containers to confirm the original post was still available and the database preserved. 

I published my image to Docker Hub and updated my README format by reading the markdown documentation and also added more up to date information including how to build and run docker.

Problems and decisions

I had to adapt my Dockerfile because Piazza uses several Python files and routers, rather than just main.py like the university's example. I also ran into errors with the database setup when running the application in Docker, so I updated database.py to use an environment variable for the database location. This allowed SQLite to use the Docker volume instead of relying on the local database file.

References and assistance

University Week 6 

AI assistance

I used ChatGPT to help debug problems I had when following/adapting the Docker and SQLite examples from the labs to my existing Piazza application. 

GitHub commit

Commit message: Docker containerisation with persistent SQLite storage

Commit URL: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/07d22305104d5c9528841f673ad17922d9f5f757 

Commit timestamp: 2026-12-10 23:22:48 UTC

Docker image

Image: adzro01/piazza-api:v1

Digest: sha256:d9d48127a1470f4d1d0d251808236ba12b13e0776b2a39b0f14f1aa30780d028

Development entry 11

Kubernetes deployment

Date 12th Dec

I followed the university lab's GKE tutorial and adapted the Kubernetes configuration for Piazza, making sure my adaptations matched the required assignment specification.

Testing

I tested Piazza through the external IP, created a post and deleted the application Pod. Kubernetes created a replacement, and I was able to retrieve the original post, showing that the database had been preserved. I collected screenshots as evidence.

Problems and decisions

I had to change the lab's Kubernetes configuration to use one replica. When I reconnected to Cloud Shell, I thought my files were missing, but the application and database were still running.

I also had a problem loading the v2 page, which I investigated using Kubernetes commands.

Sources and assistance

Advanced Cloud Computing Week 6
Advanced Cloud Computing Week 7 


GitHub commit: Kubernetes deployment

Commit link: https://github.com/Andy-BBK/piazza-fastapi-coursework/commit/f4c5e079429a4a41d9e080d0eb462c77a88b9fd9

Commit timestamp: 2026-12-12 15:48:10 UTC

Docker images: adzro01/piazza-api:v1 and adzro01/piazza-api:v2 

Digests: v2: digest: sha256:87181f37f5a56f94021dd90694904cdf89bb3aafc012b63948bccb344ea20fed



