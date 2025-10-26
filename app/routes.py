#!/usr/bin/env python3
from flask import Blueprint, render_template, request, redirect, url_for
from app.services.show_model import ShowModelService
from app.models import Tutorial 
import logging

logger = logging.getLogger(__name__)
main = Blueprint('main', __name__)

show_model = ShowModelService()

@main.route('/')
def index():
    tutorials = show_model.get_all_tutorials()
    return render_template('index.html', tutorials=tutorials)

@main.route('/add', methods=['GET', 'POST'])
def add_tutorial():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        show_model.add_tutorial(title, description)
        logger.info(f'Added tutorial: {title}')
        return redirect(url_for('main.index'))
    return render_template('add_tutorial.html')

@main.route('/tutorial/<int:tutorial_id>')
def tutorial_detail(tutorial_id):
    tutorial = show_model.get_tutorial_by_id(tutorial_id)
    if tutorial is None:
        logger.warning(f'Tutorial with id {tutorial_id} not found')
        return redirect(url_for('main.index'))
    return render_template('tutorial_detail.html', tutorial=tutorial)

@main.route('/delete/<int:tutorial_id>', methods=['POST'])
def delete_tutorial(tutorial_id):
    show_model.delete_tutorial(tutorial_id)
    logger.info(f'Deleted tutorial with id: {tutorial_id}')
    return redirect(url_for('main.index'))