BIL214 MQTT Smart Home Project

This repository was created for the BIL214 Computer Networks course project. In this project, a communication system operating on a publish-subscribe architecture using the MQTT protocol was developed. A smart home system (featuring temperature and humidity sensors) was chosen as the scenario. Additionally, a simple web interface was added to view the data in real-time.

Tools Used
Python

Mosquitto MQTT Broker (running locally on port 1883)

paho-mqtt library

Gradio (for the user interface)

Installation and Requirements
To run this project on your computer, Mosquitto must be installed and running in the background.

You can install the required Python libraries by running the following command:
pip install paho-mqtt==1.6.1 gradio

Execution Steps
The project consists of two separate files, so you will need to open two different terminal windows.

Start the Interface First:

Navigate to the project directory in your terminal and run: python subscriber_ui.py

Once this command runs, it will provide an address (usually http://127.0.0.1:7860). Open this address in your web browser and leave the interface open.

Start the Data Stream:

Open a new terminal window and run: python publisher.py

When this script starts running, it will generate random temperature and humidity data every 3 seconds and publish them to the broker. If you return to the browser interface, you will see the values updating in real-time without needing to refresh the page.

To stop the data flow, press Ctrl + C in the publisher terminal.

File Structure
publisher.py: The code that generates data and publishes it to specific topics (such as home/living_room/temperature, etc.).

subscriber_ui.py: The code that listens to the relevant topics and displays them on the web interface.
