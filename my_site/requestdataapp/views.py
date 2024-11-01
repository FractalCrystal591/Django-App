
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import Group
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render

from .forms import UserBioForm, UploadFileForm


def process_get_view(request: HttpRequest) -> HttpResponse:

    a = request.GET.get("a", "")
    b = request.GET.get("b", "")

    result = a + b

    context = {
        "a": a,
        "b": b,
        "result": result
    }
    return render(request, 'requestdataapp/request-query-params.html', context=context)


def user_form(request: HttpRequest) -> HttpResponse:
    context = {
        "form": UserBioForm(),
    }
    return render(request, 'requestdataapp/user-bio-form.html', context=context)


def handle_file_upload(request: HttpRequest) -> HttpResponse:

    # Max size 1 MB
    max_size = 1 * 1024 * 1024

    if request.method == "POST":

        form = UploadFileForm(request.POST, request.FILES)

        if form.is_valid():

            # myfile = request.FILES["myfile"]

            myfile = form.cleaned_data["file"]

            file_size = myfile.size

            if file_size > max_size:
                return render(request, 'requestdataapp/upload_error.html')

            fs = FileSystemStorage()
            filename = fs.save(myfile.name, myfile)

            print("saved file", filename)

    else:
        form = UploadFileForm()

    context = {
        "form": form
    }

    return render(request, 'requestdataapp/file-upload.html', context=context)

