from django.shortcuts import get_object_or_404, render
from .models import Choice, Course, Enrollment, Question, Submission


def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment, _ = Enrollment.objects.get_or_create(user=request.user, course=course)
    submission = Submission.objects.create(enrollment=enrollment)
    selected_ids = request.POST.getlist('choice')
    for choice_id in selected_ids:
        choice = get_object_or_404(Choice, pk=choice_id)
        submission.choices.add(choice)
    return render(
        request,
        'onlinecourse/exam_result.html',
        {'course': course, 'submission': submission},
    )


def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    total_score = sum(
        choice.question.grade
        for choice in submission.choices.all()
        if choice.is_correct
    )
    max_score = sum(question.grade for question in course.questions.all())
    context = {
        'course': course,
        'submission': submission,
        'score': total_score,
        'max_score': max_score,
    }
    return render(request, 'onlinecourse/exam_result.html', context)
