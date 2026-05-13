import yaml
from jinja2 import Environment, FileSystemLoader
import os

# Load YAML data
with open("data.yml") as file:
    data = yaml.safe_load(file)

# Load Jinja template
env = Environment(loader=FileSystemLoader("."))
template = env.get_template("router_template.j2")

# Create output folder
os.makedirs("output", exist_ok=True)

# Generate configs
for router in data["routers"]:

    config = template.render(router=router)

    filename = f"output/{router['hostname']}.cfg"

    with open(filename, "w") as f:
        f.write(config)

    print(f"{filename} generated successfully")
