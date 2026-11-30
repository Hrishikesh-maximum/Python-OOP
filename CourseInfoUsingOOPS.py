class CourseInfo:
    college_name = "Saraswati College"

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration

    def ShowInfo(self):
        print(
            "My Course Is ",
            self.course_name,
            "Duration Is ",
            self.duration,
            "College Name Is ",
            self.college_name,
        )


c1 = CourseInfo("Information Technology", 3)
c2 = CourseInfo("Computer Science", 5)
c1.ShowInfo()
c2.ShowInfo()