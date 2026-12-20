1. Create a Dockerfile that installs curl and runs curl google.com.
2. Create a Dockerfile that starts a web server on port 8080 and serves a static HTML file with the message Hello, Docker!.
3. Write a simple web server in Python that gets a name from the query string and returns Hello, <name>!. Create a Dockerfile that runs this web server on port 8080. For this exercise, you can use the python:latest image.
4. After creating the Python web server, check the image for vulnerabilities using the docker scout cves <image> command. How many vulnerabilities are there? How can you fix them?
5. Write a Python script that reads a file called data.txt and prints its content. Create a Dockerfile that copies the data.txt file to the image and runs the Python script. For this exercise, you can use the python:latest image.
6 .Change the data.txt file from the previous exercise and rebuild the image. Does the Python script print the new content?
7. Change the data.txt file from the previous exercise and run the image again without rebuilding it. Does the Python script print the new content?
8. Run the Docker image from the previous exercise with a volume mounted to the /data directory. Change the data.txt file on the host machine and see if the Python script prints the new content.
