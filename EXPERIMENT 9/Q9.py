def employee(**details):
    for k,v in details.items():
        print(k,":",v)
employee(id = 232,name = "rudra",dept="IT")