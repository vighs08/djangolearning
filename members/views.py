from django.shortcuts import render
#from students.model import students
import json
from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Student


@method_decorator(csrf_exempt, name='dispatch')
class ManageStudents(View):

    def dispatch(self, request, *args, **kwargs):
        if request.method == 'GET':
            return self.get_student_data(request)
        elif request.method == 'POST':
            return self.add_student_data(request)
        elif request.method == 'PUT':
            return self.update_student_data(request)
        elif request.method == 'DELETE':
            return self.delete_student_data(request)
        else:
            return JsonResponse({"error": "Method not allowed"}, status=405)

    def student_to_dict(self, student):
        return {
            "id": student.id,
            "student_id": student.student_id,
            "firstname": student.firstname,
            "lastname": student.lastname,
        }

    def get_student_data(self, request):
        student_id = request.GET.get('student_id')

        if not student_id:
            return JsonResponse({"error": "student_id is required"}, status=400)

        students = Student.objects.filter(student_id=student_id)
        data = [self.student_to_dict(s) for s in students]

        return JsonResponse(data, safe=False, status=200)

    def add_student_data(self, request):
        try:
            body = json.loads(request.body)

            student_id = body.get('student_id')
            firstname = body.get('firstname')
            lastname = body.get('lastname')

            if not all([student_id, firstname, lastname]):
                return JsonResponse({"success": False, "error": "Missing fields"}, status=400)

            student = Student.objects.create(
                student_id=student_id,
                firstname=firstname,
                lastname=lastname
            )

            return JsonResponse({
                "success": True,
                "data": self.student_to_dict(student)
            }, status=201)

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    def update_student_data(self, request):
        try:
            body = json.loads(request.body)
            student_id = body.get('student_id')

            if not student_id:
                return JsonResponse({"error": "student_id is required"}, status=400)

            try:
                student = Student.objects.get(student_id=student_id)
            except Student.DoesNotExist:
                return JsonResponse({"error": "Student not found"}, status=404)

            if 'firstname' in body:
                student.firstname = body['firstname']
            if 'lastname' in body:
                student.lastname = body['lastname']

            student.save()

            return JsonResponse({
                "success": True,
                "data": self.student_to_dict(student)
            }, status=200)

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    def delete_student_data(self, request):
        student_id = request.GET.get('student_id')

        if not student_id:
            return JsonResponse({"error": "student_id is required"}, status=400)

        try:
            student = Student.objects.get(student_id=student_id)
            student.delete()
            return JsonResponse({"success": True}, status=200)

        except Student.DoesNotExist:
            return JsonResponse({"error": "Student not found"}, status=404)