class PhysicsEngine:
    def __init__(self, fuel, angle, mass_dry, max_thrust):
        self.fuel = fuel
        self.mass_dry = mass_dry
        self.throttle = 0
        self.max_thrust = max_thrust
        self.angle = angle
        self.x = 0
        self.y = 0

    @property
    def mass_wet(self):
        return self.mass_dry + self.fuel

    @property
    def f_t(self):
        f_t = self.throttle * self.max_thrust
        return f_t

    def change_throttle(self, throttle):
        if throttle > 1:
            throttle = 1
        if throttle < 0:
            throttle = 0

        if self.fuel <= 0:
            self.throttle = 0
            # TODO: add throttle message reset
            return self.throttle

    def reset(self):
        pass

    def turn(self):
        pass
