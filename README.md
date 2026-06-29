# CS-340-Grazioso-Salvare-Dashboard

CS 340 Portfolio Reflection
Project Artifacts

This repository contains my completed Project Two dashboard and README from CS 340 – Client/Server Development. The project demonstrates the use of MongoDB, Python, Dash, Plotly, and Dash Leaflet to create an interactive dashboard for Grazioso Salvare.

How do you write programs that are maintainable, readable, and adaptable?

One of the most important things I learned in this course was the value of separating different parts of a program into reusable components. In Project One, I created a CRUD Python module that handled all communication with the MongoDB database. Instead of writing database code throughout the dashboard, Project Two simply imported the CRUD module whenever information was needed. This made the dashboard code easier to read, easier to debug, and easier to update because all database operations were located in one place.

Using a separate CRUD module also makes the program more adaptable. If the database connection or queries ever needed to change, those changes could be made in the CRUD module without rewriting the dashboard itself. In the future, I could reuse the same CRUD module in another dashboard, a desktop application, or a web application that needs to access the same database.

How do you approach a problem as a computer scientist?

For this project, I approached the problem by breaking it into smaller pieces. I first verified that the MongoDB database was working correctly before connecting it to the CRUD module. Once the CRUD module was working, I focused on displaying the data in the dashboard before adding the interactive filters, pie chart, and geolocation map. Testing each component individually made it easier to identify problems and correct them before moving on to the next feature.

Compared to previous programming assignments, this project required integrating several different technologies rather than writing a single program. It demonstrated how databases, backend code, and user interfaces work together to create a complete application. In future projects, I would continue using this step-by-step approach and focus on building reusable components that can be expanded as client requirements change.

What do computer scientists do, and why does it matter?

Computer scientists design software solutions that help organizations organize information and make better decisions. In this project, the dashboard provides Grazioso Salvare with an efficient way to search and evaluate shelter animals that meet specific rescue requirements. Instead of manually reviewing thousands of records, users can filter the database, view visual summaries, and identify animals using an interactive map.

Projects like this demonstrate how software can improve productivity by making large amounts of information easier to access and understand. Developing tools that automate repetitive tasks allows organizations to spend more time making informed decisions and less time searching through data.
