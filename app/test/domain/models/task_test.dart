/// Unit tests for Task model.
import 'package:flutter_test/flutter_test.dart';
import 'package:task_tracker/domain/models/task.dart';

void main() {
  group('Task Model', () {
    test('fromJson creates Task from valid JSON', () {
      final json = {
        'id': '123e4567-e89b-12d3-a456-426614174000',
        'user_id': '123e4567-e89b-12d3-a456-426614174001',
        'title': 'Test Task',
        'description': 'Test Description',
        'type': 'work',
        'status': 'todo',
        'due_date': '2024-01-01',
        'moved_from_date': null,
        'created_at': '2024-01-01T00:00:00Z',
        'updated_at': '2024-01-01T00:00:00Z',
      };

      final task = Task.fromJson(json);

      expect(task.id, '123e4567-e89b-12d3-a456-426614174000');
      expect(task.title, 'Test Task');
      expect(task.description, 'Test Description');
      expect(task.type, TaskType.work);
      expect(task.status, TaskStatus.todo);
    });

    test('toJson converts Task to valid JSON', () {
      final task = Task(
        id: '123e4567-e89b-12d3-a456-426614174000',
        userId: '123e4567-e89b-12d3-a456-426614174001',
        title: 'Test Task',
        description: 'Test Description',
        type: TaskType.work,
        status: TaskStatus.todo,
        dueDate: DateTime(2024, 1, 1),
        movedFromDate: null,
        createdAt: DateTime(2024, 1, 1),
        updatedAt: DateTime(2024, 1, 1),
      );

      final json = task.toJson();

      expect(json['id'], '123e4567-e89b-12d3-a456-426614174000');
      expect(json['title'], 'Test Task');
      expect(json['type'], 'work');
      expect(json['status'], 'todo');
    });

    test('copyWith creates new Task with updated fields', () {
      final original = Task(
        id: '123e4567-e89b-12d3-a456-426614174000',
        userId: '123e4567-e89b-12d3-a456-426614174001',
        title: 'Original Title',
        type: TaskType.work,
        status: TaskStatus.todo,
        dueDate: DateTime(2024, 1, 1),
        createdAt: DateTime(2024, 1, 1),
        updatedAt: DateTime(2024, 1, 1),
      );

      final updated = original.copyWith(
        title: 'Updated Title',
        status: TaskStatus.done,
      );

      expect(updated.title, 'Updated Title');
      expect(updated.status, TaskStatus.done);
      expect(updated.id, original.id);
      expect(updated.type, original.type);
    });
  });
}

