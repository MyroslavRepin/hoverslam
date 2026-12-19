from src.physics import PhysicsEngine

physics = PhysicsEngine(
    fuel=700,
    angle=90,
    mass_dry=300,
    max_thrust=30000,
)
print(physics.change_throttle())
print(physics.change_throttle(0.032))
physics.update(2)
print(physics.x, "", physics.y)
physics.turn(-10)
physics.reset(90, 40)
physics.update(3)
print(physics.x, "", physics.y)
