def validate_admission(func):
    def wrapper(name, *args, **kwargs):
        age = kwargs.get("age")
        course = kwargs.get("course")

        # Validation logic
        if age is None and course is None:
            print(f"{name}: ❌ Invalid → age and course both missing")
            return
        if age is None:
            print(f"{name}: ❌ Invalid → age is missing")
            return
        if course is None:
            print(f"{name}: ❌ Invalid → course is missing")
            return
        if age < 18:
            print(f"{name}: ❌ Invalid → age < 18")
            return

        # If all valid
        return func(name, age=age, course=course)

    return wrapper


@validate_admission
def admission(name, age=None, course=None):
    print(f"{name}: ✅ Admission successful in {course}")


# Test cases
admission("raj", age=19, course="IT")
admission("parth", age=16, course="CS")
admission("jay", course="IT")
admission("amit")
admission("kunal", age=22)