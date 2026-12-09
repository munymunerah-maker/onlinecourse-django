from django.shortcuts import get_object_or_404, redirect, render
from .models import Choice, Course, Enrollment, Question, Submission


def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment, _ = Enrollment.objects.get_or_create(user=request.user, course=course)
    submission = Submission.objects.create(enrollment=enrollment)
    selected_ids = request.POST.getlist('choice')
    for choice_id in selected_ids:
        choice = get_object_or_404(Choice, pk=choice_id)
        submission.choices.add(choice)
    return redirect('onlinecourse:show_exam_result', course_id=course.id, submission_id=submission.id)


def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_ids = list(submission.choices.values_list('id', flat=True))
    total_score = 0
    max_score = 0
    for question in course.questions.all():
        max_score += question.grade
        if question.is_get_score(selected_ids):
            total_score += question.grade
    context = {
        'course': course,
        'submission': submission,
        'selected_ids': selected_ids,
        'score': total_score,
        'grade': total_score,
        'max_score': max_score,
    }
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
