from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from .models import Contact


def display_contact_view(request):
    contacts = Contact.objects.all().values()
    return render(request, 'display.html', {'contact_data': contacts})


def add_contact_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        address = request.POST.get('address')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')

        # Email format validation
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, 'Invalid email format')
            return redirect('addcontact')

        # Duplicate email validation
        if Contact.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('addcontact')

        # Duplicate phone number validation
        if Contact.objects.filter(phone_number=phone_number).exists():
            messages.error(request, 'Phone number already exists')
            return redirect('addcontact')

        # Phone number validation
        if not phone_number.isdigit() or len(phone_number) != 10:
            messages.error(request, 'Phone number must be exactly 10 digits and contain only numbers')
            return redirect('addcontact')

        # Save contact
        Contact.objects.create(
            first_name=first_name,
            last_name=last_name,
            address=address,
            email=email,
            phone_number=phone_number
        )

        messages.success(request, 'Contact added successfully')
        return redirect('displaycontact')

    return render(request, 'add_contact.html', {'action': 'Add'})


def update_contact_view(request, id):
    contact = get_object_or_404(Contact, id=id)

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        address = request.POST.get('address')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')

        # Email format validation
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, 'Invalid email format')
            return redirect('updatecontact', id=id)

        # Duplicate email check excluding current record
        if Contact.objects.exclude(id=id).filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('updatecontact', id=id)

        # Duplicate phone check excluding current record
        if Contact.objects.exclude(id=id).filter(phone_number=phone_number).exists():
            messages.error(request, 'Phone number already exists')
            return redirect('updatecontact', id=id)

        # Phone number validation
        if not phone_number.isdigit() or len(phone_number) != 10:
            messages.error(request, 'Phone number must be exactly 10 digits and contain only numbers')
            return redirect('updatecontact', id=id)

        # Update values
        contact.first_name = first_name
        contact.last_name = last_name
        contact.address = address
        contact.email = email
        contact.phone_number = phone_number
        contact.save()

        messages.success(request, 'Contact updated successfully')
        return redirect('displaycontact')

    return render(request, 'add_contact.html', {
        'action': 'Update',
        'contact': contact
    })


def delete_contact_view(request, id):
    contact = get_object_or_404(Contact, id=id)
    contact.delete()
    messages.success(request, 'Contact deleted successfully')
    return redirect('displaycontact')