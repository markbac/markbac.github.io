---
date: 2025-02-18T09:12:00
authors:
  - markbac
categories:
  - Architecture as Code
slug: structurizr
---

# Structurizr: Bringing the C4 Model to Life in Code

When it comes to documenting and visualising software architecture, the C4 model offers a structured and effective approach. But what if you could write your C4 model as text, and have the diagrams drawn for you? That’s where **Structurizr** comes in. In this post, we'll explore how Structurizr makes the C4 model even more powerful by allowing you to define, visualise, and update your architecture in code. You can then keep it beside the system it describes, and change both together.

<!-- more -->

As an architect, I’ve found that Structurizr is a game-changer for architecture diagrams. They are easy to generate, easy to compare with last month’s, and simple to fit into the development process. Let’s dive into how Structurizr works and how you can use it to implement the C4 model in your projects.

## What is Structurizr?

**Structurizr** is a set of tools that allows you to define and visualise software architecture using the **C4 model**. It takes a code-first approach, meaning that you can define your system’s architecture in a simple, programmatic way, and then automatically generate high-quality diagrams. Structurizr supports the entire C4 hierarchy, from system context diagrams to code-level diagrams, enabling you to capture architecture at various levels of abstraction.

Structurizr is built around the idea that architecture documentation should be an integral part of your development process—just like the code itself. By storing the definitions in version control, you can change the diagrams in the same piece of work as the code. Structurizr doesn’t read your code, so somebody still has to make that change. Changes to architecture are also visible to everyone on the team.

## Key Features of Structurizr

1. **Code-Based Definition**: Instead of manually creating diagrams in a graphical tool, you define your architecture using a domain-specific language (DSL) or programmatically using the Structurizr SDK. This allows your architecture to be stored as code, making it versionable, testable, and integrated into your CI/CD pipeline.
    
2. **Flexible Diagram Generation**: Once your architecture is defined in code, Structurizr generates high-quality, interactive diagrams at various levels of abstraction. You can generate context, container, component, and code-level diagrams, all tailored to your needs.
    
3. **Automated Updates**: By integrating Structurizr into your development workflow, your architecture diagrams are redrawn whenever the architecture code changes. Every diagram that shows the same part changes with it.
    
4. **Runs on Your Own Machine or Server**: The `local` version runs on your own computer for writing and viewing, and is free. The `server` version is for sharing with a team, and needs a licence. They take the place of Structurizr Lite, the on-premises version and the old cloud service. Older instructions still mention those, so follow the [current documentation](https://docs.structurizr.com/) instead.
    
5. **Collaboration-Friendly**: Since the architecture definitions are stored in version control, team members can collaborate on the architecture just like they would on any other part of the codebase. Pull requests and code reviews ensure that changes to the architecture are discussed and validated before being merged.
    

## How Structurizr Works with the C4 Model

To get started with Structurizr, you need to define your system’s architecture using the C4 model. Here’s a breakdown of how you would go about this:

### 1\. Define Your System Context

The first step is to define your system context. This is the highest level in the C4 model and shows how your system interacts with external users and systems. In Structurizr, you can define your system context diagram in code, specifying the system and the people, external systems, and other entities it interacts with.

Here’s an example of how you might define the system context in the Structurizr DSL:

```java
workspace {

    model {
        user = person "User" {
            description "A person who uses the system"
        }
        
        system = softwareSystem "MySystem" {
            description "A system that provides services to users"
        }
        
        user -> system "Uses"
    }

    views {
        systemContext system {
            include *
            autolayout lr
        }
    }
}

```

This code defines a system called “MySystem” and a user who interacts with it. It also generates a system context diagram that shows this relationship.

### 2\. Break Down the System into Containers

Next, you can define the **containers** within your system. A container is a deployable unit of your software (e.g., a web application, microservice, or database). In the code, you define the containers and how they interact with each other. Here’s an example:

```java
workspace {

    model {
        user = person "User" {
            description "A person who uses the system"
        }

        system = softwareSystem "MySystem" {
            description "A system that provides services to users"
            
            webApp = container "Web Application" {
                description "A web application that users interact with"
                technology "JavaScript, HTML, CSS"
            }
            
            apiService = container "API Service" {
                description "Handles business logic and data processing"
                technology "Java"
            }
            
            database = container "Database" {
                description "Stores user and order data"
                technology "MySQL"
            }
            
            user -> webApp "Uses"
            webApp -> apiService "Calls"
            apiService -> database "Reads from and writes to"
        }
    }

    views {
        container system {
            include *
            autolayout lr
        }
    }
}

```

In this example, the system is broken down into three containers: a web application, an API service, and a database. The relationships between these containers are also defined, and Structurizr automatically generates a container diagram showing how they interact.

### 3\. Define Components Within Each Container

After defining the containers, you can drill down further and define the **components** within each container. Components are the building blocks of a container and represent a piece of functionality, like a service or a data access layer.

Here’s how you might define the components of the API service container. The descriptions of the other containers are left out to keep it short:

```java
workspace {

    model {
        system = softwareSystem "MySystem" {
            webApp = container "Web Application"
            database = container "Database"

            apiService = container "API Service" {
                description "Handles business logic and data processing"
                technology "Java"

                userService = component "User Service" {
                    description "Manages user-related operations"
                }

                orderService = component "Order Service" {
                    description "Handles order-related operations"
                }
            }

            webApp -> userService "Looks up users"
            webApp -> orderService "Places orders"
            userService -> database "Reads and writes users"
            orderService -> database "Reads and writes orders"
        }
    }

    views {
        component apiService {
            include *
            autolayout lr
        }
    }
}

```

This code defines two components inside the **API Service** container: the **User Service** and the **Order Service**. The arrows come from the web application that calls them, and go to the database that they use. A container always sits inside its software system, and a part can’t have an arrow to something inside itself. Structurizr generates a component diagram to reflect this structure.

### 4\. Visualising Code-Level Detail (Optional)

If necessary, you can also dive into the **code-level** detail, defining classes, methods, or functions that make up each component. This is usually done using a UML-style class diagram or sequence diagrams. This level of detail can be valuable for developers when they need to understand the inner workings of a component.

## Benefits of Using Structurizr

1. **Automation**: Structurizr makes it easy to automate architecture diagram creation. With Structurizr in your CI/CD pipeline, every change to the model redraws the diagrams that depend on it.
    
2. **Version Control**: Since your architecture definitions are stored in code, they can be managed using version control systems like Git. This allows you to track changes, collaborate effectively, and revert to previous versions if needed.
    
3. **Collaboration**: Structurizr facilitates collaboration by making the architecture definitions accessible to all team members. Developers can suggest changes, architects can review them, and everyone can have a clear, up-to-date view of the system’s architecture.
    
4. **Clarity**: By integrating the C4 model into your development workflow, you make architecture diagrams an integral part of the system design process. This ensures that the architecture is always clear and understandable, even as the system evolves.
    

## Conclusion

Structurizr is an excellent tool for bringing the **C4 model** to life in a code-driven, automated way. It draws the diagrams for you and keeps them consistent with each other. Keeping them true to the system is still your job, and is easier when both live in the same place. Whether you're working on a small application or a large, complex system, Structurizr enables you to document and visualise your architecture with clarity and precision.

In the next post, we'll explore common **architecture anti-patterns** that can arise when using the C4 model and Structurizr, and how to avoid them. Stay tuned!
