metros = float(input("Distância em metros: "))

km = metros /1000
hm = metros /100
dam = metros /10
dc = metros *10
cm = metros *100
mm = metros *1000
print("{}km".format(km))
print("{}hm".format(hm))
print("{}dam".format(dam))
print("{:.0f}dc".format(dc))
print("{:.0f}cm".format(cm))
print("{:.0f}mm".format(mm))