
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "change-this-development-secret-key"


# --------------------------------------------------
# COURSE INFORMATION - 50 COURSES
# Original 17 courses are preserved.
# 33 additional courses have been added.
# --------------------------------------------------


COURSE_DATA = {

    # ==================================================
    # COURSES 1-17: ORIGINAL COURSES
    # ==================================================

    "Web Development": {
        "description": "Learn to create structured, styled and interactive websites.",
        "icon": "bi-code-slash", "color": "teal",
        "subcourses": {
            "HTML": [
                {"title": "Basic Structure of an HTML Page", "video_id": "UB1O30fR-EE"},
                {"title": "HTML Forms", "video_id": "fNcJuPIZ2WE"}
            ],
            "CSS": [
                {"title": "CSS Fundamentals", "video_id": "yfoY53QXEnI"}
            ]
        }
    },

    "Python Programming": {
        "description": "Build programming skills with Python fundamentals.",
        "icon": "bi-filetype-py", "color": "amber",
        "subcourses": {
            "Python Basics": [
                {"title": "Python for Beginners", "video_id": "rfscVS0vtbw"},
                {"title": "Python Basics in One Hour", "video_id": "kqtD5dpn9C8"}
            ],
            "Functions and Loops": [
                {"title": "Python Functions", "video_id": "9Os0o3wzS_I"}
            ]
        }
    },

    "Machine Learning": {
        "description": "Discover how computers learn patterns from data.",
        "icon": "bi-graph-up-arrow", "color": "purple",
        "subcourses": {
            "ML Fundamentals": [
                {"title": "Machine Learning for Beginners", "video_id": "Gv9_4yMHFhI"}
            ]
        }
    },

    "Artificial Intelligence": {
        "description": "Explore intelligent systems and the foundations of AI.",
        "icon": "bi-cpu", "color": "blue",
        "subcourses": {
            "AI Fundamentals": [
                {"title": "Introduction to Artificial Intelligence", "video_id": "ad79nYk2keg"}
            ]
        }
    },

    "Ethical Hacking": {
        "description": "Understand cybersecurity concepts and ethical security testing.",
        "icon": "bi-shield-lock", "color": "green",
        "subcourses": {
            "Cybersecurity Basics": [
                {"title": "Introduction to Ethical Hacking", "video_id": "3Kq1MIfTWCE"}
            ]
        }
    },

    "Kotlin": {
        "description": "Learn Kotlin syntax and programming fundamentals.",
        "icon": "bi-code-square", "color": "purple",
        "subcourses": {
            "Kotlin Basics": [
                {"title": "Kotlin for Beginners", "video_id": "F9UC9DY-vIU"}
            ]
        }
    },

    "Amazon Web Services (AWS)": {
        "description": "Explore cloud services and the AWS platform.",
        "icon": "bi-cloud", "color": "amber",
        "subcourses": {
            "AWS Fundamentals": [
                {"title": "AWS Cloud Fundamentals", "video_id": "ulprqHHWlng"}
            ]
        }
    },

    "SQL": {
        "description": "Learn to query, organize and manage relational data.",
        "icon": "bi-database", "color": "blue",
        "subcourses": {
            "SQL Fundamentals": [
                {"title": "SQL Full Course for Beginners", "video_id": "HXV3zeQKqGY"},
                {"title": "SQL Joins", "video_id": "9yeOJ0ZMUYw"}
            ]
        }
    },

    "Unity": {
        "description": "Get started with interactive and 2D/3D game development.",
        "icon": "bi-controller", "color": "teal",
        "subcourses": {
            "Unity Basics": [
                {"title": "Unity Beginner Tutorial", "video_id": "gB1F9G0JXOo"}
            ]
        }
    },

    "Java Programming": {
        "description": "Study object-oriented programming with Java.",
        "icon": "bi-cup-hot", "color": "amber",
        "subcourses": {
            "Java Basics": [
                {"title": "Java Programming for Beginners", "video_id": "eIrMbAQSU34"}
            ]
        }
    },

    "C Programming": {
        "description": "Understand the foundations of structured programming.",
        "icon": "bi-braces", "color": "blue",
        "subcourses": {
            "C Fundamentals": [
                {"title": "C Programming for Beginners", "video_id": "KJgsSFOSQv0"}
            ]
        }
    },

    "C++ Programming": {
        "description": "Learn C++ programming and object-oriented concepts.",
        "icon": "bi-code-square", "color": "purple",
        "subcourses": {
            "C++ Basics": [
                {"title": "C++ Programming for Beginners", "video_id": "vLnPwxZdW4Y"}
            ]
        }
    },

    "JavaScript": {
        "description": "Make websites interactive with JavaScript.",
        "icon": "bi-braces-asterisk", "color": "amber",
        "subcourses": {
            "JavaScript Basics": [
                {"title": "JavaScript Full Course for Beginners", "video_id": "W6NZfCO5SIk"}
            ]
        }
    },

    "Data Science": {
        "description": "Explore data analysis, processing and visualization.",
        "icon": "bi-bar-chart-line", "color": "green",
        "subcourses": {
            "Data Science Fundamentals": [
                {"title": "Introduction to Data Science", "video_id": "ua-CiDNNj30"}
            ],
            "Python for Data Analysis": [
                {"title": "Pandas Tutorial", "video_id": "vmEHCJofslg"}
            ]
        }
    },

    "Android Development": {
        "description": "Discover the basics of building Android applications.",
        "icon": "bi-phone", "color": "teal",
        "subcourses": {
            "Android Fundamentals": [
                {"title": "Android Development Introduction", "video_id": "fis26HvvDII"}
            ]
        }
    },

    "Cloud Computing": {
        "description": "Understand cloud concepts, services and deployment models.",
        "icon": "bi-cloud-check", "color": "blue",
        "subcourses": {
            "Cloud Fundamentals": [
                {"title": "Cloud Computing Fundamentals", "video_id": "M988_fsOSWo"}
            ]
        }
    },

    "Computer Networks": {
        "description": "Learn how devices communicate across networks.",
        "icon": "bi-diagram-3", "color": "purple",
        "subcourses": {
            "Networking Basics": [
                {"title": "Computer Networking Full Course", "video_id": "qiQR5rTSshw"}
            ]
        }
    },

    # ==================================================
    # COURSES 18-50: PREVIOUSLY ADDED COURSES
    # ==================================================

    "Bootstrap": {
        "description": "Build responsive websites using the Bootstrap framework.",
        "icon": "bi-bootstrap", "color": "purple",
        "subcourses": {
            "Bootstrap Fundamentals": [
                {"title": "Bootstrap for Beginners", "video_id": "4sosXZsdy-s"}
            ]
        }
    },

    "React.js": {
        "description": "Build modern user interfaces using React.",
        "icon": "bi-code-square", "color": "blue",
        "subcourses": {
            "React Fundamentals": [
                {"title": "React JS Full Course", "video_id": "bMknfKXc2ko"}
            ]
        }
    },

    "Node.js": {
        "description": "Learn server-side JavaScript development with Node.js.",
        "icon": "bi-terminal", "color": "green",
        "subcourses": {
            "Node.js Fundamentals": [
                {"title": "Node.js Full Course", "video_id": "Oe421EPjeBE"}
            ]
        }
    },

    "Express.js": {
        "description": "Create web applications and APIs using Express.js.",
        "icon": "bi-hdd-network", "color": "teal",
        "subcourses": {
            "Express Fundamentals": [
                {"title": "Express.js Beginner Tutorial", "video_id": "SccSCuHhOw0"}
            ]
        }
    },

    "Django": {
        "description": "Develop web applications using the Python Django framework.",
        "icon": "bi-globe", "color": "green",
        "subcourses": {
            "Django Fundamentals": [
                {"title": "Django Web Development for Beginners", "video_id": "F5mRW0jo-U4"}
            ]
        }
    },

    "Flask": {
        "description": "Build lightweight web applications using the Flask framework.",
        "icon": "bi-flask", "color": "blue",
        "subcourses": {
            "Flask Fundamentals": [
                {"title": "Flask Python Web Development Tutorial", "video_id": "Z1RJmh_OqeA"}
            ]
        }
    },

    "PHP Programming": {
        "description": "Learn PHP for dynamic websites and server-side development.",
        "icon": "bi-filetype-php", "color": "purple",
        "subcourses": {
            "PHP Basics": [
                {"title": "PHP for Beginners", "video_id": "OK_Jcev2Nuw"}
            ]
        }
    },

    "TypeScript": {
        "description": "Write structured and type-safe JavaScript applications.",
        "icon": "bi-filetype-tsx", "color": "blue",
        "subcourses": {
            "TypeScript Basics": [
                {"title": "TypeScript Full Course", "video_id": "30LWjhZzg50"}
            ]
        }
    },

    "Data Structures and Algorithms": {
        "description": "Develop problem-solving skills using data structures and algorithms.",
        "icon": "bi-diagram-3", "color": "amber",
        "subcourses": {
            "DSA Fundamentals": [
                {"title": "Data Structures and Algorithms Course", "video_id": "8hly31xKli0"}
            ]
        }
    },

    "Git and GitHub": {
        "description": "Learn version control and collaborative software development.",
        "icon": "bi-github", "color": "teal",
        "subcourses": {
            "Version Control Basics": [
                {"title": "Git and GitHub for Beginners", "video_id": "RGOj5yH7evk"}
            ]
        }
    },

    "Linux": {
        "description": "Understand Linux commands, file systems and operating basics.",
        "icon": "bi-terminal", "color": "amber",
        "subcourses": {
            "Linux Fundamentals": [
                {"title": "Linux for Beginners", "video_id": "sWbUDq4S6Y8"}
            ]
        }
    },

    "Operating Systems": {
        "description": "Study processes, memory management and operating system concepts.",
        "icon": "bi-pc-display", "color": "blue",
        "subcourses": {
            "OS Fundamentals": [
                {"title": "Operating Systems Course for Beginners", "video_id": "26QPDBe-NB8"}
            ]
        }
    },

    "Database Management Systems": {
        "description": "Understand database architecture, transactions and data management.",
        "icon": "bi-server", "color": "purple",
        "subcourses": {
            "DBMS Fundamentals": [
                {"title": "DBMS Complete Course", "video_id": "kBdlM6hNDAE"}
            ]
        }
    },

    "MongoDB": {
        "description": "Learn document-oriented database management using MongoDB.",
        "icon": "bi-database-fill", "color": "green",
        "subcourses": {
            "MongoDB Basics": [
                {"title": "MongoDB Full Course", "video_id": "c2M-rlkkT5o"}
            ]
        }
    },

    "PostgreSQL": {
        "description": "Explore relational database management using PostgreSQL.",
        "icon": "bi-database", "color": "blue",
        "subcourses": {
            "PostgreSQL Basics": [
                {"title": "PostgreSQL Full Course", "video_id": "qw--VYL_pxg"}
            ]
        }
    },

    "Microsoft Excel": {
        "description": "Learn spreadsheets, formulas, functions and data organization.",
        "icon": "bi-file-earmark-spreadsheet", "color": "green",
        "subcourses": {
            "Excel Fundamentals": [
                {"title": "Excel for Beginners", "video_id": "Vl0H-qTclOg"}
            ]
        }
    },

    "Power BI": {
        "description": "Create interactive dashboards and business data visualizations.",
        "icon": "bi-bar-chart", "color": "amber",
        "subcourses": {
            "Power BI Fundamentals": [
                {"title": "Power BI Full Course", "video_id": "AGrl-H87pRU"}
            ]
        }
    },

    "Tableau": {
        "description": "Analyze data and create visual reports using Tableau.",
        "icon": "bi-pie-chart", "color": "blue",
        "subcourses": {
            "Tableau Fundamentals": [
                {"title": "Tableau for Beginners", "video_id": "aHaOIvR00So"}
            ]
        }
    },

    "NumPy": {
        "description": "Perform numerical computing and array operations with Python.",
        "icon": "bi-calculator", "color": "purple",
        "subcourses": {
            "NumPy Basics": [
                {"title": "NumPy Complete Tutorial", "video_id": "QUT1VHiLmmI"}
            ]
        }
    },

    "Pandas": {
        "description": "Learn data manipulation and analysis using the Pandas library.",
        "icon": "bi-table", "color": "teal",
        "subcourses": {
            "Pandas Fundamentals": [
                {"title": "Pandas Python Tutorial", "video_id": "vmEHCJofslg"}
            ]
        }
    },

    "Deep Learning": {
        "description": "Explore neural networks and advanced machine learning techniques.",
        "icon": "bi-diagram-2", "color": "purple",
        "subcourses": {
            "Deep Learning Fundamentals": [
                {"title": "Deep Learning for Beginners", "video_id": "6M5VXKLf4D4"}
            ]
        }
    },

    "Natural Language Processing": {
        "description": "Learn how computers process and understand human language.",
        "icon": "bi-chat-dots", "color": "blue",
        "subcourses": {
            "NLP Fundamentals": [
                {"title": "Natural Language Processing Introduction", "video_id": "8rXD5-xhemo"}
            ]
        }
    },

    "Computer Vision": {
        "description": "Understand image processing and computer-based visual recognition.",
        "icon": "bi-camera", "color": "teal",
        "subcourses": {
            "Computer Vision Basics": [
                {"title": "Computer Vision for Beginners", "video_id": "01sAkU_NvOY"}
            ]
        }
    },

    "Generative AI": {
        "description": "Explore AI systems that generate text, images and other content.",
        "icon": "bi-stars", "color": "purple",
        "subcourses": {
            "Generative AI Fundamentals": [
                {"title": "Introduction to Generative AI", "video_id": "mEsleV16qdo"}
            ]
        }
    },

    "Prompt Engineering": {
        "description": "Learn to create effective prompts for AI tools and applications.",
        "icon": "bi-chat-square-text", "color": "amber",
        "subcourses": {
            "Prompt Engineering Basics": [
                {"title": "Prompt Engineering for Beginners", "video_id": "H4YK_7MAckk"}
            ]
        }
    },

    "Docker": {
        "description": "Learn containerization and application deployment using Docker.",
        "icon": "bi-box", "color": "blue",
        "subcourses": {
            "Docker Fundamentals": [
                {"title": "Docker for Beginners", "video_id": "fqMOX6JJhGo"}
            ]
        }
    },

    "Kubernetes": {
        "description": "Understand container orchestration and Kubernetes architecture.",
        "icon": "bi-boxes", "color": "teal",
        "subcourses": {
            "Kubernetes Basics": [
                {"title": "Kubernetes for Beginners", "video_id": "X48VuDVv0do"}
            ]
        }
    },

    "DevOps": {
        "description": "Explore software development automation and deployment practices.",
        "icon": "bi-infinity", "color": "green",
        "subcourses": {
            "DevOps Fundamentals": [
                {"title": "DevOps for Beginners", "video_id": "j5Zsa_eOXeY"}
            ]
        }
    },

    "Blockchain": {
        "description": "Understand blockchain technology, smart contracts and decentralized systems.",
        "icon": "bi-link-45deg", "color": "purple",
        "subcourses": {
            "Blockchain Fundamentals": [
                {"title": "Blockchain Technology Explained", "video_id": "gyMwXuJrbJQ"}
            ]
        }
    },

    "Flutter": {
        "description": "Build cross-platform mobile applications using Flutter.",
        "icon": "bi-phone", "color": "blue",
        "subcourses": {
            "Flutter Fundamentals": [
                {"title": "Flutter Course for Beginners", "video_id": "VPvVD8t02U8"}
            ]
        }
    },

    "React Native": {
        "description": "Develop cross-platform mobile applications using React Native.",
        "icon": "bi-phone-flip", "color": "teal",
        "subcourses": {
            "React Native Basics": [
                {"title": "React Native for Beginners", "video_id": "0-S5a0eXPoc"}
            ]
        }
    },

    "Go Programming": {
        "description": "Learn Go programming for efficient and scalable applications.",
        "icon": "bi-code", "color": "blue",
        "subcourses": {
            "Go Fundamentals": [
                {"title": "Golang for Beginners", "video_id": "un6ZyFkqFKo"}
            ]
        }
    },

    "Rust Programming": {
        "description": "Explore systems programming with the Rust programming language.",
        "icon": "bi-gear", "color": "amber",
        "subcourses": {
            "Rust Fundamentals": [
                {"title": "Rust Programming for Beginners", "video_id": "zF34dRivLOw"}
            ]
        }
    },

    # ==================================================
    # COURSES 51-100: NEW COURSES
    # ==================================================

    "Ruby Programming": {
        "description": "Learn Ruby syntax and object-oriented programming.",
        "icon": "bi-gem", "color": "purple",
        "subcourses": {
            "Ruby Basics": [
                {"title": "Ruby Programming Fundamentals", "video_id": "t_ispmWmdjY"}
            ]
        }
    },

    "Swift Programming": {
        "description": "Develop applications using Apple's Swift programming language.",
        "icon": "bi-apple", "color": "blue",
        "subcourses": {
            "Swift Basics": [
                {"title": "Swift Programming for Beginners", "video_id": "8Xg7E9shq0U"}
            ]
        }
    },

    "R Programming": {
        "description": "Learn statistical computing and data analysis with R.",
        "icon": "bi-graph-up", "color": "teal",
        "subcourses": {
            "R Fundamentals": [
                {"title": "R Programming for Beginners", "video_id": "fDRa82lxzaU"}
            ]
        }
    },

    "Scala Programming": {
        "description": "Explore functional and object-oriented programming with Scala.",
        "icon": "bi-code", "color": "amber",
        "subcourses": {
            "Scala Basics": [
                {"title": "Scala Programming Introduction", "video_id": "D8P7z3W6b9M"}
            ]
        }
    },

    "Perl Programming": {
        "description": "Learn Perl scripting and text processing fundamentals.",
        "icon": "bi-file-code", "color": "purple",
        "subcourses": {
            "Perl Basics": [
                {"title": "Perl Programming Introduction", "video_id": "WEghIXs8F6c"}
            ]
        }
    },

    "MATLAB": {
        "description": "Learn numerical computing and engineering simulations using MATLAB.",
        "icon": "bi-calculator", "color": "blue",
        "subcourses": {
            "MATLAB Fundamentals": [
                {"title": "MATLAB for Beginners", "video_id": "T_ekAD7U-wU"}
            ]
        }
    },

    "Assembly Language": {
        "description": "Understand low-level programming and processor instructions.",
        "icon": "bi-cpu", "color": "amber",
        "subcourses": {
            "Assembly Basics": [
                {"title": "Assembly Language Fundamentals", "video_id": "ViNnfoE56V8"}
            ]
        }
    },

    "Data Analytics": {
        "description": "Discover how to interpret data and support business decisions.",
        "icon": "bi-bar-chart-line", "color": "green",
        "subcourses": {
            "Analytics Fundamentals": [
                {"title": "Data Analytics for Beginners", "video_id": "yZvFH7B6gKI"}
            ]
        }
    },

    "Big Data": {
        "description": "Learn techniques for processing and analyzing large datasets.",
        "icon": "bi-database-fill-gear", "color": "purple",
        "subcourses": {
            "Big Data Fundamentals": [
                {"title": "Big Data Explained", "video_id": "bAyrObl7TYE"}
            ]
        }
    },

    "Apache Hadoop": {
        "description": "Understand distributed storage and processing using Hadoop.",
        "icon": "bi-hdd-stack", "color": "amber",
        "subcourses": {
            "Hadoop Basics": [
                {"title": "Hadoop Tutorial for Beginners", "video_id": "aReuLtY0YMI"}
            ]
        }
    },

    "Apache Spark": {
        "description": "Explore fast distributed data processing using Apache Spark.",
        "icon": "bi-lightning", "color": "blue",
        "subcourses": {
            "Spark Fundamentals": [
                {"title": "Apache Spark Introduction", "video_id": "_C8kWso4ne4"}
            ]
        }
    },

    "Data Engineering": {
        "description": "Learn how to build and maintain reliable data pipelines.",
        "icon": "bi-diagram-3", "color": "teal",
        "subcourses": {
            "Data Engineering Basics": [
                {"title": "Data Engineering for Beginners", "video_id": "qWru-b6m030"}
            ]
        }
    },

    "Statistics": {
        "description": "Understand statistical methods for interpreting and analyzing data.",
        "icon": "bi-percent", "color": "green",
        "subcourses": {
            "Statistics Fundamentals": [
                {"title": "Statistics for Beginners", "video_id": "xxpc-HPKN28"}
            ]
        }
    },

    "Mathematics for Computer Science": {
        "description": "Study mathematical foundations used in computer science.",
        "icon": "bi-infinity", "color": "purple",
        "subcourses": {
            "Discrete Mathematics": [
                {"title": "Discrete Mathematics Introduction", "video_id": "p6u5k6b7x8Y"}
            ]
        }
    },

    "Cybersecurity": {
        "description": "Learn security principles and techniques for protecting systems.",
        "icon": "bi-shield-check", "color": "green",
        "subcourses": {
            "Security Fundamentals": [
                {"title": "Cybersecurity for Beginners", "video_id": "inWWhr5tnEA"}
            ]
        }
    },

    "Cryptography": {
        "description": "Explore encryption, hashing and secure communication.",
        "icon": "bi-lock", "color": "blue",
        "subcourses": {
            "Cryptography Basics": [
                {"title": "Cryptography Fundamentals", "video_id": "j_8PLI_wCVU"}
            ]
        }
    },

    "Network Security": {
        "description": "Understand network threats, firewalls and security controls.",
        "icon": "bi-shield-lock", "color": "purple",
        "subcourses": {
            "Network Security Basics": [
                {"title": "Network Security Introduction", "video_id": "E03gh1huvW4"}
            ]
        }
    },

    "Penetration Testing": {
        "description": "Learn authorized security testing and vulnerability assessment.",
        "icon": "bi-bug", "color": "amber",
        "subcourses": {
            "Pen Testing Basics": [
                {"title": "Penetration Testing Introduction", "video_id": "WnN6dbos5u8"}
            ]
        }
    },

    "Computer Architecture": {
        "description": "Study processor organization, memory and computer components.",
        "icon": "bi-motherboard", "color": "blue",
        "subcourses": {
            "Architecture Fundamentals": [
                {"title": "Computer Architecture Basics", "video_id": "Ol8D69VKX2k"}
            ]
        }
    },

    "Software Engineering": {
        "description": "Learn software development processes and engineering practices.",
        "icon": "bi-kanban", "color": "teal",
        "subcourses": {
            "Software Engineering Basics": [
                {"title": "Software Engineering Introduction", "video_id": "u0NjNiV5a7U"}
            ]
        }
    },

    "Software Testing": {
        "description": "Understand software testing methods and quality assurance.",
        "icon": "bi-check2-circle", "color": "green",
        "subcourses": {
            "Testing Fundamentals": [
                {"title": "Software Testing for Beginners", "video_id": "sO8eGL6SFsA"}
            ]
        }
    },

    "Manual Testing": {
        "description": "Learn test cases, test scenarios and manual testing techniques.",
        "icon": "bi-clipboard-check", "color": "amber",
        "subcourses": {
            "Manual Testing Basics": [
                {"title": "Manual Testing Tutorial", "video_id": "k8s6x9Y5x9M"}
            ]
        }
    },

    "Automation Testing": {
        "description": "Explore automated testing tools and testing workflows.",
        "icon": "bi-robot", "color": "purple",
        "subcourses": {
            "Automation Basics": [
                {"title": "Automation Testing Introduction", "video_id": "j7VZsCCnptM"}
            ]
        }
    },

    "Selenium": {
        "description": "Automate browser testing using Selenium WebDriver.",
        "icon": "bi-browser-chrome", "color": "blue",
        "subcourses": {
            "Selenium Fundamentals": [
                {"title": "Selenium Python Tutorial", "video_id": "b5b7j6s6Z6Q"}
            ]
        }
    },

    "REST API Development": {
        "description": "Learn to design and build RESTful web services.",
        "icon": "bi-cloud-arrow-up", "color": "teal",
        "subcourses": {
            "REST API Basics": [
                {"title": "REST API Concepts", "video_id": "lsMQRaeKNDk"}
            ]
        }
    },

    "Postman": {
        "description": "Test APIs and organize requests using Postman.",
        "icon": "bi-send", "color": "amber",
        "subcourses": {
            "Postman Fundamentals": [
                {"title": "Postman API Testing Tutorial", "video_id": "VywxIQ2ZXw4"}
            ]
        }
    },

    "GraphQL": {
        "description": "Learn flexible API development and data querying with GraphQL.",
        "icon": "bi-diagram-2", "color": "purple",
        "subcourses": {
            "GraphQL Basics": [
                {"title": "GraphQL for Beginners", "video_id": "ed8SzALpx1Q"}
            ]
        }
    },

    "Microservices": {
        "description": "Understand distributed application architecture and microservices.",
        "icon": "bi-boxes", "color": "blue",
        "subcourses": {
            "Microservices Fundamentals": [
                {"title": "Microservices Architecture Explained", "video_id": "rv4LlmLmVWk"}
            ]
        }
    },

    "System Design": {
        "description": "Learn to design scalable and reliable software systems.",
        "icon": "bi-diagram-3-fill", "color": "teal",
        "subcourses": {
            "System Design Basics": [
                {"title": "System Design for Beginners", "video_id": "m8Icp_Cid5o"}
            ]
        }
    },

    "UI UX Design": {
        "description": "Understand user interface and user experience design principles.",
        "icon": "bi-palette", "color": "purple",
        "subcourses": {
            "Design Fundamentals": [
                {"title": "UI UX Design for Beginners", "video_id": "c9Wg6Cb_YlU"}
            ]
        }
    },

    "Figma": {
        "description": "Create digital interfaces and prototypes using Figma.",
        "icon": "bi-vector-pen", "color": "amber",
        "subcourses": {
            "Figma Fundamentals": [
                {"title": "Figma Tutorial for Beginners", "video_id": "FTFaQWZBqQ8"}
            ]
        }
    },

    "Game Development": {
        "description": "Learn the foundations of designing and developing video games.",
        "icon": "bi-controller", "color": "green",
        "subcourses": {
            "Game Development Basics": [
                {"title": "Game Development for Beginners", "video_id": "IlKaB1etrik"}
            ]
        }
    },

    "Unreal Engine": {
        "description": "Explore 3D game creation using Unreal Engine.",
        "icon": "bi-controller", "color": "blue",
        "subcourses": {
            "Unreal Fundamentals": [
                {"title": "Unreal Engine Beginner Tutorial", "video_id": "k-zMkzmduqI"}
            ]
        }
    },

    "Internet of Things": {
        "description": "Understand connected devices and IoT communication systems.",
        "icon": "bi-router", "color": "teal",
        "subcourses": {
            "IoT Fundamentals": [
                {"title": "Internet of Things Introduction", "video_id": "LlhmzVL5bm8"}
            ]
        }
    },

    "Arduino": {
        "description": "Learn microcontroller programming and electronic prototyping.",
        "icon": "bi-cpu", "color": "green",
        "subcourses": {
            "Arduino Basics": [
                {"title": "Arduino for Beginners", "video_id": "fJWR7dBuc18"}
            ]
        }
    },

    "Raspberry Pi": {
        "description": "Explore small-computer projects and embedded programming.",
        "icon": "bi-motherboard", "color": "amber",
        "subcourses": {
            "Raspberry Pi Basics": [
                {"title": "Raspberry Pi Beginner Tutorial", "video_id": "BpJCAafw2qE"}
            ]
        }
    },

    "Embedded Systems": {
        "description": "Study hardware and software integration in embedded devices.",
        "icon": "bi-cpu-fill", "color": "purple",
        "subcourses": {
            "Embedded Fundamentals": [
                {"title": "Embedded Systems Introduction", "video_id": "kJH0w9P8W2A"}
            ]
        }
    },

    "Robotics": {
        "description": "Learn robotics fundamentals, sensors and automation.",
        "icon": "bi-robot", "color": "blue",
        "subcourses": {
            "Robotics Basics": [
                {"title": "Robotics for Beginners", "video_id": "mW5Y3W9n7sQ"}
            ]
        }
    },

    "Computer Graphics": {
        "description": "Understand rendering, 2D and 3D graphics concepts.",
        "icon": "bi-bounding-box", "color": "purple",
        "subcourses": {
            "Graphics Fundamentals": [
                {"title": "Computer Graphics Introduction", "video_id": "r8Gj5-g-9e4"}
            ]
        }
    },

    "Digital Marketing": {
        "description": "Learn online marketing, SEO and digital campaign strategies.",
        "icon": "bi-megaphone", "color": "amber",
        "subcourses": {
            "Digital Marketing Basics": [
                {"title": "Digital Marketing for Beginners", "video_id": "nU-IIXBWlS4"}
            ]
        }
    },

    "Search Engine Optimization": {
        "description": "Improve website visibility using search engine optimization.",
        "icon": "bi-search", "color": "green",
        "subcourses": {
            "SEO Fundamentals": [
                {"title": "SEO for Beginners", "video_id": "xsVTqzratPs"}
            ]
        }
    },

    "Computer Fundamentals": {
        "description": "Learn computer basics, hardware, software and operating concepts.",
        "icon": "bi-pc", "color": "blue",
        "subcourses": {
            "Computer Basics": [
                {"title": "Computer Fundamentals for Beginners", "video_id": "O5nskjZ_GoI"}
            ]
        }
    },

    "Microsoft Word": {
        "description": "Learn document creation, formatting and productivity features.",
        "icon": "bi-file-earmark-word", "color": "blue",
        "subcourses": {
            "Word Fundamentals": [
                {"title": "Microsoft Word Beginner Tutorial", "video_id": "TIf4hC7p5Z0"}
            ]
        }
    },

    "Microsoft PowerPoint": {
        "description": "Create professional presentations and visual slides.",
        "icon": "bi-file-earmark-ppt", "color": "amber",
        "subcourses": {
            "PowerPoint Fundamentals": [
                {"title": "PowerPoint for Beginners", "video_id": "KBTvPpGmNc4"}
            ]
        }
    },

    "Agile and Scrum": {
        "description": "Understand Agile principles, Scrum roles and project workflows.",
        "icon": "bi-kanban-fill", "color": "teal",
        "subcourses": {
            "Agile Fundamentals": [
                {"title": "Agile and Scrum for Beginners", "video_id": "XU0llRltyFM"}
            ]
        }
    },

    "Technical Interview Preparation": {
        "description": "Prepare for technical interviews with core computer science concepts.",
        "icon": "bi-person-workspace", "color": "purple",
        "subcourses": {
            "Interview Fundamentals": [
                {"title": "Technical Interview Preparation", "video_id": "1qw5ITr3k9E"}
            ]
        }
    },

    "Aptitude and Logical Reasoning": {
        "description": "Improve quantitative aptitude and logical problem-solving skills.",
        "icon": "bi-lightbulb", "color": "amber",
        "subcourses": {
            "Aptitude Basics": [
                {"title": "Quantitative Aptitude for Beginners", "video_id": "p6U6x4u1Y5M"}
            ]
        }
    },

    "Data Structures in Python": {
        "description": "Practice lists, stacks, queues, trees and other Python data structures.",
        "icon": "bi-list-nested", "color": "blue",
        "subcourses": {
            "Python Data Structures": [
                {"title": "Python Data Structures Tutorial", "video_id": "pkYVOmU3MgA"}
            ]
        }
    },

    "Object Oriented Programming": {
        "description": "Learn classes, objects, inheritance and polymorphism.",
        "icon": "bi-diagram-2", "color": "purple",
        "subcourses": {
            "OOP Fundamentals": [
                {"title": "Object Oriented Programming Explained", "video_id": "pTB0EiLXUC8"}
            ]
        }
    },

    "Computer Algorithms": {
        "description": "Understand searching, sorting and algorithm design techniques.",
        "icon": "bi-diagram-3", "color": "green",
        "subcourses": {
            "Algorithm Fundamentals": [
                {"title": "Algorithms for Beginners", "video_id": "8hly31xKli0"}
            ]
        }
    },

    "Information Security": {
        "description": "Learn information protection, security policies and risk management.",
        "icon": "bi-shield-check", "color": "teal",
        "subcourses": {
            "Information Security Basics": [
                {"title": "Information Security Fundamentals", "video_id": "A6bJf9f5G4A"}
            ]
        }
    },

    "Mobile App Development": {
        "description": "Explore the process of planning and building mobile applications.",
        "icon": "bi-phone", "color": "blue",
        "subcourses": {
            "Mobile Development Basics": [
                {"title": "Mobile App Development Introduction", "video_id": "Vb0p8Q7p7kM"}
            ]
        }
    },

    "Web Accessibility": {
        "description": "Create inclusive websites that can be used by everyone.",
        "icon": "bi-universal-access", "color": "green",
        "subcourses": {
            "Accessibility Fundamentals": [
                {"title": "Web Accessibility Introduction", "video_id": "20SHvU2PKsM"}
            ]
        }
    },

    "Web Performance Optimization": {
        "description": "Improve website speed, loading time and performance.",
        "icon": "bi-speedometer2", "color": "amber",
        "subcourses": {
            "Performance Basics": [
                {"title": "Web Performance Optimization", "video_id": "AQqFZ5t8uNc"}
            ]
        }
    },

    "API Development": {
        "description": "Learn how applications communicate through APIs.",
        "icon": "bi-plug", "color": "purple",
        "subcourses": {
            "API Fundamentals": [
                {"title": "API Development for Beginners", "video_id": "GZvSYJDk-us"}
            ]
        }
    },

    "Natural Language Understanding": {
        "description": "Explore language interpretation and text understanding systems.",
        "icon": "bi-chat-left-text", "color": "blue",
        "subcourses": {
            "NLU Fundamentals": [
                {"title": "Natural Language Understanding Basics", "video_id": "8rXD5-xhemo"}
            ]
        }
    },

    "Ethical AI": {
        "description": "Understand fairness, transparency and responsible AI development.",
        "icon": "bi-shield-check", "color": "teal",
        "subcourses": {
            "Responsible AI Basics": [
                {"title": "Responsible AI Introduction", "video_id": "b9u5e4Y5X9A"}
            ]
        }
    },

    "Reinforcement Learning": {
        "description": "Learn how agents make decisions through rewards and interaction.",
        "icon": "bi-joystick", "color": "purple",
        "subcourses": {
            "RL Fundamentals": [
                {"title": "Reinforcement Learning Introduction", "video_id": "JgvyzIkgxF0"}
            ]
        }
    },

    "Neural Networks": {
        "description": "Understand artificial neurons and neural network architectures.",
        "icon": "bi-diagram-2-fill", "color": "blue",
        "subcourses": {
            "Neural Network Basics": [
                {"title": "Neural Networks Explained", "video_id": "aircAruvnKk"}
            ]
        }
    },

    "MLOps": {
        "description": "Learn deployment, monitoring and management of machine learning systems.",
        "icon": "bi-gear-wide-connected", "color": "green",
        "subcourses": {
            "MLOps Fundamentals": [
                {"title": "MLOps Introduction", "video_id": "ZVWg18AXXuE"}
            ]
        }
    },

    "Computer Forensics": {
        "description": "Explore digital evidence collection and forensic investigation.",
        "icon": "bi-search-heart", "color": "amber",
        "subcourses": {
            "Forensics Basics": [
                {"title": "Digital Forensics Introduction", "video_id": "0Jr7Q1p6X9A"}
            ]
        }
    },

    "Wireless Networking": {
        "description": "Understand Wi-Fi, wireless communication and network standards.",
        "icon": "bi-wifi", "color": "blue",
        "subcourses": {
            "Wireless Basics": [
                {"title": "Wireless Networking Fundamentals", "video_id": "VwN0X7b9M2A"}
            ]
        }
    },

    "Internet Protocols": {
        "description": "Study TCP/IP, HTTP, DNS and other internet communication protocols.",
        "icon": "bi-globe2", "color": "teal",
        "subcourses": {
            "Protocol Fundamentals": [
                {"title": "Internet Protocols Explained", "video_id": "4oQ4Q5b6F8M"}
            ]
        }
    },

    "Virtualization": {
        "description": "Learn virtual machines, hypervisors and virtual infrastructure.",
        "icon": "bi-pc-display-horizontal", "color": "purple",
        "subcourses": {
            "Virtualization Basics": [
                {"title": "Virtualization Fundamentals", "video_id": "FZR0rG3HKIk"}
            ]
        }
    },

    "Microsoft Azure": {
        "description": "Explore Microsoft's cloud platform and its core services.",
        "icon": "bi-cloud", "color": "blue",
        "subcourses": {
            "Azure Fundamentals": [
                {"title": "Microsoft Azure Fundamentals", "video_id": "NKEFWyqJ5XA"}
            ]
        }
    },

    "Google Cloud Platform": {
        "description": "Learn cloud infrastructure and services offered by Google Cloud.",
        "icon": "bi-cloud-fill", "color": "green",
        "subcourses": {
            "Google Cloud Basics": [
                {"title": "Google Cloud Platform Introduction", "video_id": "4D3X6Xl5c_Y"}
            ]
        }
    },

    "Computer Science Fundamentals": {
        "description": "Explore foundational concepts in computer science and computing.",
        "icon": "bi-book", "color": "amber",
        "subcourses": {
            "CS Fundamentals": [
                {"title": "Computer Science Fundamentals", "video_id": "zOjov-2OZ0E"}
            ]
        }
    }

}



# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():

    if session.get("learner"):
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# --------------------------------------------------
# SIGNUP PAGE
# --------------------------------------------------

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please complete all fields.", "warning")
            return render_template("signup.html")

        # Demo signup without database storage
        session["learner"] = name
        session["email"] = email

        flash("Welcome! Your demo session has started.", "success")

        return redirect(url_for("dashboard"))

    return render_template("signup.html")


# --------------------------------------------------
# LOGIN PAGE
# --------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not email or not password:
            flash("Enter your email and password.", "warning")
            return render_template("login.html")

        # Demo login without database authentication
        session["learner"] = (
            email.split("@")[0].replace(".", " ").title()
            or "Learner"
        )

        session["email"] = email

        flash("You are now logged in to the demo platform.", "success")

        return redirect(url_for("dashboard"))

    return render_template("login.html")


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

@app.route("/dashboard")
def dashboard():

    if not session.get("learner"):
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        courses=COURSE_DATA,
        learner=session["learner"]
    )


# --------------------------------------------------
# ALL COURSES PAGE
# --------------------------------------------------

@app.route("/all-courses")
def all_courses():

    if not session.get("learner"):
        return redirect(url_for("login"))

    return render_template(
        "all_courses.html",
        courses=COURSE_DATA,
        learner=session["learner"]
    )


# --------------------------------------------------
# COURSE PAGE
# --------------------------------------------------

@app.route("/courses/<path:course_name>")
def courses(course_name):

    if not session.get("learner"):
        return redirect(url_for("login"))

    course = COURSE_DATA.get(course_name)

    if course is None:
        flash("That course could not be found.", "warning")
        return redirect(url_for("dashboard"))

    return render_template(
        "courses.html",
        course_name=course_name,
        course=course
    )


# --------------------------------------------------
# VIDEO LESSON PAGE
# --------------------------------------------------

@app.route("/play/<path:course_name>/<path:subcategory>/<path:topic>")
def play(course_name, subcategory, topic):

    if not session.get("learner"):
        return redirect(url_for("login"))

    course = COURSE_DATA.get(course_name)

    if not course:
        return redirect(url_for("dashboard"))

    topics = course["subcourses"].get(subcategory, [])

    selected_topic = next(
        (item for item in topics if item["title"] == topic),
        None
    )

    if not selected_topic:
        flash("That lesson could not be found.", "warning")

        return redirect(
            url_for("courses", course_name=course_name)
        )

    return render_template(
        "play.html",
        course_name=course_name,
        subcategory=subcategory,
        topic=selected_topic,
        topics=topics
    )


# --------------------------------------------------
# RECOMMENDATIONS PAGE
# --------------------------------------------------

@app.route("/recommendations")
def recommendations():

    if not session.get("learner"):
        return redirect(url_for("login"))

    courses = []

    for course_name, course in COURSE_DATA.items():

        lessons = []

        for subcategory, topics in course["subcourses"].items():

            for topic in topics:

                lessons.append({
                    "id": f"{course_name}|||{subcategory}|||{topic['title']}",
                    "title": topic["title"]
                })

        courses.append({
            "name": course_name,
            "description": course["description"],
            "icon": course["icon"],
            "color": course["color"],
            "lessons": lessons,
            "total_lessons": len(lessons)
        })

    return render_template(
        "recommendations.html",
        courses=courses
    )


# --------------------------------------------------
# PROFILE PAGE
# --------------------------------------------------

@app.route("/profile", methods=["GET", "POST"])
def profile():

    if not session.get("learner"):
        return redirect(url_for("login"))

    if request.method == "POST":

        new_name = request.form.get("name", "").strip()

        if new_name:
            session["learner"] = new_name
            flash("Profile updated successfully!", "success")
        else:
            flash("Name cannot be empty.", "warning")

        return redirect(url_for("profile"))

    lesson_ids = []

    for course_name, course in COURSE_DATA.items():

        for subcategory, topics in course["subcourses"].items():

            for topic in topics:

                lesson_ids.append(
                    f"{course_name}|||{subcategory}|||{topic['title']}"
                )

    return render_template(
        "profile.html",
        learner=session["learner"],
        email=session.get("email", ""),
        course_count=len(COURSE_DATA),
        lesson_count=len(lesson_ids),
        lesson_ids=lesson_ids,
        completed_count=0,
        percentage=0
    )


# --------------------------------------------------
# SETTINGS PAGE
# --------------------------------------------------

@app.route("/settings")
def settings():

    if not session.get("learner"):
        return redirect(url_for("login"))

    return render_template(
        "settings.html",
        learner=session["learner"]
    )


# --------------------------------------------------
# PROGRESS PAGE
# --------------------------------------------------

@app.route("/progress")
def progress():

    if not session.get("learner"):
        return redirect(url_for("login"))

    lessons = []

    for course_name, course in COURSE_DATA.items():

        for subcategory, topics in course["subcourses"].items():

            for topic in topics:

                lesson = {
                    "id": f"{course_name}|||{subcategory}|||{topic['title']}",
                    "course": course_name,
                    "subcategory": subcategory,
                    "title": topic["title"]
                }

                lessons.append(lesson)

    return render_template(
        "progress.html",
        lessons=lessons,
        course_names=list(COURSE_DATA.keys()),
        total_lessons=len(lessons)
    )


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("login"))


# --------------------------------------------------
# RUN FLASK APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)
