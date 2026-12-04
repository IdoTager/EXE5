class Body:

    def __init__(self, mass, heat_capacity, temperature):
        # check that the values make sense
        if mass <= 0:
            raise ValueError("Mass must be bigger than 0")
        if heat_capacity <= 0:
            raise ValueError("Heat capacity must be bigger than 0")
        if temperature < 0:
            raise ValueError("Temperature must be 0 or more")

        self.mass = mass                    # kg
        self.heat_capacity = heat_capacity  # J/kg°C
        self.temperature = temperature      # °C

    def add_heat(self, heat):
        # heat in J, can be negative
        delta_temperature = heat / (self.mass * self.heat_capacity)
        self.temperature = self.temperature + delta_temperature
        return self.temperature


if __name__ == "__main__":
    test_body = Body(100, 0.15, 200)
    print(test_body.add_heat(20))
    print(test_body.add_heat(-40))
