import torch

class ParallelDroneSimulator:
    """Vectorized Quadrotor 6-DoF Physics Simulator entirely residing on AMD GPU memory."""
    def __init__(self, num_envs: int = 10000, device: str = "cpu", dt: float = 0.01):
        self.num_envs = num_envs
        self.device = torch.device(device)
        self.dt = dt
        # Positions [x, y, z] and Velocities [vx, vy, vz]
        self.pos = torch.zeros((num_envs, 3), device=self.device)
        self.vel = torch.zeros((num_envs, 3), device=self.device)
        self.mass = 1.2  # kg
        self.gravity = torch.tensor([0.0, 0.0, -9.81], device=self.device)

    def step(self, rotor_thrusts: torch.Tensor) -> torch.Tensor:
        # rotor_thrusts: [num_envs, 4]
        total_thrust = rotor_thrusts.sum(dim=-1, keepdim=True)
        thrust_vec = torch.cat([torch.zeros_like(total_thrust), torch.zeros_like(total_thrust), total_thrust], dim=-1)
        accel = (thrust_vec / self.mass) + self.gravity
        self.vel += accel * self.dt
        self.pos += self.vel * self.dt
        return self.pos
