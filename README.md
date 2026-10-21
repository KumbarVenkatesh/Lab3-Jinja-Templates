Lab 3: Router Configuration with Python and Jinja2

Generates Cisco IOS configurations for four routers (R1 to R4) from a YAML data file and a Jinja2 template.

**src/data.yml** holds each router's hostname, loopback address and 802.1Q sub-interfaces
**src/router_template.j2** is the IOS template (loopback, sub-interfaces, RIP version 2)
**src/generate_config.py** renders one configuration file per router into src/output/

How to run:
cd src
pip install -r requirements.txt
python generate_config.py

The generated files are **output/R1.cfg** to **output/R4.cfg**.
