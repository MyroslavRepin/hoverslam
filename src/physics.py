import math


class PhysicsEngine:
    def __init__(self, fuel, angle, mass_dry, max_thrust):
        self.fuel = fuel
        self.fuel_cons = 8
        self.mass_dry = mass_dry
        self.throttle = 0.0
        self.max_thrust = max_thrust
        self.angle = angle
        self.x = 0
        self.y = 0
        self.g = 9.81
        self.vx = 0.0
        self.vy = 0.0

    @property
    def mass_wet(self):
        return self.mass_dry + self.fuel

    @property
    def f_t(self):
        f_t = self.throttle * self.max_thrust
        return f_t

    @property
    def f_y(self):
        f_y = self.f_t * math.sin(math.radians(self.angle))
        return f_y

    @property
    def f_x(self):
        f_x = self.f_t * math.cos(math.radians(self.angle))
        return f_x

    @property
    def f_g(self):
        return self.mass_wet * self.g

    @property
    def f_nety(self):
        return self.f_y - self.f_g

    @property
    def a_nety(self):
        return self.f_nety / self.mass_wet

    @property
    def ax(self):
        return self.f_x / self.mass_wet

    @property
    def tilt(self):
        return self.angle - 90

    def change_throttle(self, throttle_change: float = 0.1):
        """Default throttle change is 0.1"""
        # Note: Throttle is between 0->1
        if self.throttle > 1:
            self.throttle = 1
        if self.throttle < 0:
            self.throttle = 0

        self.throttle += throttle_change

        if self.fuel <= 0:
            self.throttle = 0
            # TODO: add throttle message reset
            return self.throttle
        return self.throttle

    def cut_throttle(self):
        self.throttle = 0
        return self.throttle

    def turn(self, theta: int = 0):
        self.angle += theta
        return self.angle

    def update(self, dt):
        self.fuel -= self.fuel_cons * self.throttle * dt
        self.vy += self.a_nety * dt
        self.vx += self.ax * dt
        self.y += round(self.vy * dt)
        self.x += round(self.vx * dt)

    def reset(self, term_width, term_height):
        import random

        self.x = random.randint(0, term_width)
        self.y = term_height - 10
        self.vx = 0
        self.vy = 0
        self.throttle = 0
        self.angle = 90
