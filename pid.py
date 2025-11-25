class PIDController:
    def __init__(self, Kp, Ki, Kd, target=0, integral_limit=100):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.target = target
        self.integral_limit = integral_limit

        self.previous_error = 0
        self.integral = 0

    def compute(self, current_value):
        error = self.target - current_value

        proportional = self.Kp * error

        self.integral += error
        self.integral = max(min(self.integral, self.integral_limit), -self.integral_limit)
        integral_part = self.Ki * self.integral

        derivative = error - self.previous_error
        derivative_part = self.Kd * derivative

        control = proportional + integral_part + derivative_part

        self.previous_error = error

        return control

    def reset(self):
        self.previous_error = 0
        self.integral = 0