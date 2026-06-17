import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def circumference(self):
        return 2 * math.pi * self.radius
```

```python
# Test qilish
circle = Circle(5)
print(circle.circumference())
