doxxing = [
    {"name":"Egemen Sütlaç", "country":"deuschtland", "ip":"85.214.132.117"},
    {"name":"Oleksandr Butkovskyi", "country":"deuschtland", "ip":"93.228.245.97"},
    {"name":"Kaan Çakı", "country":"turkiye", "ip":"151.250.182.112"},
    {"name":"Onur Sönük", "country":"turkiye", "ip":"31.223.56.236"},
    {"name":"Fulya Yıldız", "country":"turkiye", "ip":"176.53.2.122"}
]

for hunt in doxxing:  
    print(hunt["name"], hunt["country"], hunt["ip"], sep=", ")