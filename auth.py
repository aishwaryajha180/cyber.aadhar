# auth.py

from flask import session, redirect, url_for
from functools import wraps
from typing import Callable

def is_user_logged_in() -> bool:
    """
    ✅ Checks whether the current user is logged in.
    :return: True if logged in, False otherwise.
    """
    return session.get('logged_in', False)

def login_required(view_func: Callable):
    """
    ✅ Decorator to protect routes that require authentication.
    Redirects to login page if user is not logged in.
    
    :param view_func: The view function to wrap
    :return: Wrapped function
    """
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not is_user_logged_in():
            return redirect(url_for('login'))
        return view_func(*args, **kwargs)
    
    return wrapper
