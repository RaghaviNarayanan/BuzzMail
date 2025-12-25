Project Description and Flow

This project is an automated news collection and email notification system focused on renewable energy updates. It uses Python and Selenium to visit trusted news websites, collect the latest renewable energy headlines, and send them to the user through email. The goal of the project is to save time by automatically gathering important news instead of checking multiple websites manually.

When the program starts, a Chrome browser is launched using Selenium WebDriver. The browser runs in headless mode, which means it works in the background without opening a visible window. Proper browser settings such as language, screen size, and user agent are applied to ensure smooth and reliable access to the websites. Cookie consent pop-ups are automatically detected and accepted so that the scraping process is not interrupted.

The system then visits renewable energy news sections from multiple sources, including Economic Times Industry Renewables, Economic Times Energy Renewables, and Renewable Watch. For each website, the program scrolls the page gently to load dynamic content and waits until the news elements appear on the screen. Once the content is available, the program extracts the latest news headlines along with their corresponding links. Duplicate links are avoided, and only a limited number of recent articles are collected to keep the output concise and relevant.

After collecting the news from all sources, the extracted headlines and links are organized into clearly labeled sections based on the website they came from. This formatted content is prepared in both plain text and HTML so it can be displayed properly in an email.

Finally, the program connects to a Gmail account using a secure app password and sends an email containing the latest renewable energy news to the specified recipient. The email includes clickable links so the user can directly open the full articles. Once the email is sent successfully, the program ends.

Overall, the project flow starts with automated web browsing, followed by data extraction, content formatting, and ends with email delivery. This project demonstrates the practical use of web automation, web scraping, and email integration to build a real-world information monitoring system.
