async function fetchExpenses(){
    const res = await fetch('/api/expenses');
    const data = await res.json();
    const tbody = document.querySelector('#expenses-table tbody');
    tbody.innerHTML = '';
    data.forEach(item => {
        const tr = document.createElement('tr');
        tr.innerHTML = `<td>${item.id}</td>
                        <td>${item.title}</td>
                        <td>${item.amount.toFixed(2)}</td>
                        <td>${item.category || ''}</td>
                        <td>${item.date}</td>
                        <td><button data-id="${item.id}" class="del">Delete</button></td>`;
        tbody.appendChild(tr);
    });
    document.querySelectorAll('.del').forEach(btn => btn.addEventListener('click', async (e) => {
        const id = e.target.dataset.id;
        await fetch('/api/expenses/' + id, { method: 'DELETE' });
        await refreshAll();
    }));
}

async function fetchTotal(){
    const res = await fetch('/api/total');
    const data = await res.json();
    document.getElementById('total').textContent = Number(data.total).toFixed(2);
}

async function refreshAll(){
    await Promise.all([fetchExpenses(), fetchTotal()]);
}

document.getElementById('expense-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const f = e.target;
    const payload = {
        title: f.title.value,
        amount: f.amount.value,
        category: f.category.value,
        date: f.date.value
    };
    const res = await fetch('/api/expenses', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify(payload)
    });
    if (res.status === 201) {
        f.reset();
        await refreshAll();
    } else {
        const err = await res.json();
        alert(err.error || 'Could not add expense');
    }
});

// initial load
refreshAll();
