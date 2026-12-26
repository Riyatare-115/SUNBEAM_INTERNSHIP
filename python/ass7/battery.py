#Q14.Create a class Battery with capacity Create a class Mobile that contains a Battery object.Display mobile and battery details.


class Battery:
    def __init__(self, capacity):
        self.capacity = capacity

    def display_battery(self):
        print("Battery Capacity:", self.capacity)


class Mobile:
    def __init__(self, mobile_name, battery):
        self.mobile_name = mobile_name
        self.battery = battery

    def display_mobile(self):
        print("Mobile Name:", self.mobile_name)
        self.battery.display_battery()


b1 = Battery("5000 mAh")


m1 = Mobile("Samsung", b1)

# Display details
m1.display_mobile()