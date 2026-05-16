/* static/js/bizflow.js
   BizFlow — client-side helpers.
   1. Auto-dismiss flash messages after 4 seconds.
   2. Invoice formset: "Add Row" button clones the last formset row.
   3. Invoice total: live calculation of line items.
*/

document.addEventListener('DOMContentLoaded', function () {

  // ── 1. AUTO-DISMISS ALERTS ──────────────────────────────────────────────────
  document.querySelectorAll('.alert').forEach(function (el) {
    setTimeout(function () {
      el.style.transition = 'opacity .4s';
      el.style.opacity = '0';
      setTimeout(function () { el.remove(); }, 400);
    }, 4000);
  });

  // ── 2. FORMSET "ADD ROW" ─────────────────────────────────────────────────────
  var addBtn = document.getElementById('add-formset-row');
  if (addBtn) {
    addBtn.addEventListener('click', function () {
      var formsetBody = document.getElementById('formset-body');
      var totalForms  = document.getElementById('id_items-TOTAL_FORMS');
      var currentIdx  = parseInt(totalForms.value, 10);

      // Clone the first row and update its index
      var firstRow = formsetBody.querySelector('tr.formset-row');
      if (!firstRow) return;

      var newRow = firstRow.cloneNode(true);

      // Update all name/id attributes: items-0-xxx → items-N-xxx
      newRow.querySelectorAll('input, select').forEach(function (el) {
        ['name', 'id'].forEach(function (attr) {
          if (el.getAttribute(attr)) {
            el.setAttribute(attr, el.getAttribute(attr).replace(/-\d+-/, '-' + currentIdx + '-'));
          }
        });
        el.value = '';                         // Clear cloned values
        if (el.type === 'checkbox') el.checked = false;
      });

      formsetBody.appendChild(newRow);
      totalForms.value = currentIdx + 1;

      // Re-attach live total listener on the new row
      attachRowListeners(newRow);
      updateInvoiceTotal();
    });
  }

  // ── 3. LIVE INVOICE TOTAL ────────────────────────────────────────────────────
  function attachRowListeners(row) {
    row.querySelectorAll('input[name*="quantity"], input[name*="unit_price"]')
      .forEach(function (inp) {
        inp.addEventListener('input', updateInvoiceTotal);
      });
  }

  function updateInvoiceTotal() {
    var total = 0;
    document.querySelectorAll('tr.formset-row').forEach(function (row) {
      var deleteCheck = row.querySelector('input[name*="DELETE"]');
      if (deleteCheck && deleteCheck.checked) return;

      var qty   = parseFloat(row.querySelector('input[name*="quantity"]')?.value) || 0;
      var price = parseFloat(row.querySelector('input[name*="unit_price"]')?.value) || 0;
      total += qty * price;
    });
    var el = document.getElementById('invoice-total-display');
    if (el) el.textContent = '$' + total.toFixed(2);
  }

  // Attach listeners to pre-existing rows
  document.querySelectorAll('tr.formset-row').forEach(attachRowListeners);
  updateInvoiceTotal();

  // ── 4. DELETE CHECKBOX STRIKETHROUGH ─────────────────────────────────────────
  document.querySelectorAll('input[name*="DELETE"]').forEach(function (cb) {
    cb.addEventListener('change', function () {
      var row = cb.closest('tr');
      if (row) row.style.opacity = cb.checked ? '.35' : '1';
      updateInvoiceTotal();
    });
  });

});
