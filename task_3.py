#Задание 3
#Нужно написать три класса для спортивных соревнований — разные способы начислять спортсменам очки:
#1️⃣ PointsForPlace — количество очков равно месту, которое занял спортсмен.
#2️⃣ PointsForMeters — количество очков высчитывается с учётом расстояния, на которое спортсмен метнул диск. 
#3️⃣ TotalPoints — умеет работать и с местом спортсмена, и с расстоянием.

class PointsForPlace:
    @staticmethod
    def get_points_for_place(place: int):
        points = 0
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
        elif place <= 0:
            print('Спортсмен не может занять нулевое или отрицательное место')
        else:
            points = 101 - place

        return points

class PointsForMeters:
    @staticmethod
    def get_points_for_meters(meters: int):
        points = 0
        if meters < 0:
            print('Количество метров не может быть отрицательным')
        else:
            points = 0.5 * meters

        return points


class TotalPoints(PointsForPlace, PointsForMeters):
    def get_total_points(self, meters, place):
        total = self.get_points_for_meters(meters) + self.get_points_for_place(place)
        return total

points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10)) 