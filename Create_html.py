import sys
from os import path

# Get base path
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = path.dirname(path.abspath(__file__))

# Read file content
file_list = ['tv_data.txt', 'ftp_data.txt', 'international_data.txt']
server_list = []
for file in file_list:
    with open(path.join(base_path, 'Active_servers', file), 'r') as f:
        server_list.append(f.read().split('\n'))

# Write html file
start = """
<!DOCTYPE html>
<html>
<head>
<title>
Active Server list By FTP Hunter
</title>
<style>
.h1others {
  text-align: center;
  font-size: 400%;
  color: green;
  font-family: Courier, sans-serif;
}
.h1alart {
  text-align: center;
  font-size: 400%;
  color: red;
  font-family: Courier, sans-serif;
}
a {
  display: block;
  text-align: center;
  font-size: 200%;
  text-decoration: none;
  font-family: Courier, sans-serif;
}
a:active {
  color: red;
}
</style>
</head>
<body>
<h1 class="h1alart">Note: Some of the servers might not work properly or might appear in wrong category</h1>
<br><br>
"""
end = """
</body>
</html>
"""

header_list = ['TV Servers: ', 'FTP Servers: ', 'INTERNATIONAL Servers: ']
with open(path.join(base_path, 'Active_servers', 'Active_servers_by_FTP_Hunter.html'), 'w') as f:
    f.write(start)
    for servers, header in zip(server_list, header_list):
        f.write(f'<h1 class="h1others">{header}</h1>\n')
        [f.write(f'<a href="{i}" target="_blank">{i}</a><br>\n') for i in servers]
        f.write('<br><br><br><br>')
    f.write(end)
