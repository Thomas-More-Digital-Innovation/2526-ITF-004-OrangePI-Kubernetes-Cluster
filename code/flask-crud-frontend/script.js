$(document).ready(function() {
    const apiUrl = window.BACKEND_URL || 'http://localhost:5000/entries';

    // Fetch and display entries
    function fetchEntries() {
        $.get(apiUrl, function(entries) {
            let rows = '';
            entries.forEach(entry => {
                rows += `
                    <tr data-id="${entry.id}">
                        <td>${entry.title}</td>
                        <td>${entry.description}</td>
                        <td>${entry.status ? 'Completed' : 'Pending'}</td>
                        <td>
                            <button class="toggle-status">${entry.status ? 'Mark as Pending' : 'Mark as Completed'}</button>
                            <button class="delete-entry">Delete</button>
                        </td>
                    </tr>
                `;
            });
            $('#entries-table tbody').html(rows);
        });
    }

    // Add new entry
    $('#add-entry-form').submit(function(e) {
        e.preventDefault();
        const title = $('#title').val();
        const description = $('#description').val();
        $.ajax({
            url: apiUrl,
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({ title, description }),
            success: function() {
                fetchEntries();
                $('#title').val('');
                $('#description').val('');
            }
        });
    });

    // Toggle entry status
    $('#entries-table').on('click', '.toggle-status', function() {
        const row = $(this).closest('tr');
        const id = row.data('id');
        $.ajax({
            url: `${apiUrl}/${id}/toggle`,
            method: 'PATCH',
            success: function() {
                fetchEntries();
            }
        });
    });

    // Delete entry
    $('#entries-table').on('click', '.delete-entry', function() {
        const row = $(this).closest('tr');
        const id = row.data('id');
        $.ajax({
            url: `${apiUrl}/${id}`,
            method: 'DELETE',
            success: function() {
                fetchEntries();
            }
        });
    });

    fetchEntries();
});
