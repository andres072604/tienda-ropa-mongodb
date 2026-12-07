const $ = (selector) => document.querySelector(selector);
const state = { apiUrl: sessionStorage.getItem('tiendaApiUrl') || 'http://127.0.0.1:5000/api/v1', token: sessionStorage.getItem('tiendaApiToken') || '', garments: [], brands: [] };

$('#apiUrl').value = state.apiUrl;
$('#apiToken').value = state.token;

function apiBase() { return $('#apiUrl').value.trim().replace(/\/+$/, ''); }

async function apiRequest(path, options = {}) {
  const response = await fetch(`${apiBase()}${path}`, {
    ...options,
    headers: { Authorization: `Bearer ${$('#apiToken').value.trim()}`, ...(options.body ? { 'Content-Type': 'application/json' } : {}), ...options.headers }
  });
  if (response.status === 204) return null;
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(body.error || `La API respondió con error ${response.status}.`);
  return body;
}

function showNotice(message, type = 'info') {
  const notice = $('#notice');
  notice.textContent = message;
  notice.className = `notice ${type}`;
  notice.hidden = false;
}

function clearNotice() { $('#notice').hidden = true; }

function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, (character) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[character]);
}

function brandName(id) {
  const brand = state.brands.find((item) => String(item._id) === String(id));
  return brand ? brand.nombre : `Marca ${id ?? 'sin asignar'}`;
}

function renderGarments() {
  const body = $('#garmentsBody');
  $('#garmentCount').textContent = `${state.garments.length} ${state.garments.length === 1 ? 'prenda' : 'prendas'}`;
  if (!state.garments.length) {
    body.innerHTML = '<tr><td class="empty-row" colspan="6">No hay prendas registradas. Agrega la primera con “Nueva prenda”.</td></tr>';
    return;
  }
  body.innerHTML = state.garments.map((garment) => `
    <tr>
      <td>${escapeHtml(garment._id)}</td>
      <td class="garment-name">${escapeHtml(garment.nombre)}</td>
      <td>${escapeHtml(brandName(garment.id_marca))}</td>
      <td class="price">₡ ${Number(garment.precio).toLocaleString('es-CR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</td>
      <td><span class="stock-pill ${Number(garment.stock) < 5 ? 'low' : ''}">${escapeHtml(garment.stock)}</span></td>
      <td><div class="actions"><button class="row-button" type="button" data-action="edit" data-id="${escapeHtml(garment._id)}">Editar</button><button class="row-button delete" type="button" data-action="delete" data-id="${escapeHtml(garment._id)}">Eliminar</button></div></td>
    </tr>`).join('');
}

function renderBrands() {
  const select = $('#garmentBrand');
  select.innerHTML = '<option value="">Selecciona una marca</option>' + state.brands.map((brand) => `<option value="${escapeHtml(brand._id)}">${escapeHtml(brand.nombre)}</option>`).join('');
}

async function loadData() {
  clearNotice();
  $('#refreshButton').disabled = true;
  try {
    const [garments, brands] = await Promise.all([apiRequest('/prendas'), apiRequest('/marca')]);
    state.garments = Array.isArray(garments) ? garments : [];
    state.brands = Array.isArray(brands) ? brands : [];
    renderBrands();
    renderGarments();
    $('#connectionState').textContent = 'Conectada';
    $('#connectionState').classList.add('connected');
    showNotice('Conexión lista. Los datos se cargaron desde la API.', 'success');
  } catch (error) {
    $('#connectionState').textContent = 'Error de conexión';
    $('#connectionState').classList.remove('connected');
    showNotice(`${error.message} Revisa la dirección, el token y que la API esté encendida.`, 'error');
  } finally {
    $('#refreshButton').disabled = false;
  }
}


async function loadReports() {
  try {
    const [brands, garments, topBrands] = await Promise.all([
      apiRequest('/reportes/marcas-con-ventas'),
      apiRequest('/reportes/prendas-vendidas-stock'),
      apiRequest('/reportes/top-marcas')
    ]);

    $('#brandsReportBody').innerHTML = brands.length
      ? brands.map(brand => `
          <tr>
            <td>${escapeHtml(brand.nombre)}</td>
            <td>${escapeHtml(brand.pais)}</td>
          </tr>
        `).join('')
      : '<tr><td colspan="2" class="empty-row">No hay marcas con ventas.</td></tr>';

    $('#garmentsReportBody').innerHTML = garments.length
      ? garments.map(garment => `
          <tr>
            <td>${escapeHtml(garment.prenda)}</td>
            <td>${escapeHtml(garment.cantidad_vendida)}</td>
            <td>${escapeHtml(garment.stock_restante)}</td>
          </tr>
        `).join('')
      : '<tr><td colspan="3" class="empty-row">No hay prendas vendidas.</td></tr>';

    $('#topBrandsReportBody').innerHTML = topBrands.length
      ? topBrands.map(brand => `
          <tr>
            <td>${escapeHtml(brand.marca)}</td>
            <td>${escapeHtml(brand.cantidad_ventas)}</td>
          </tr>
        `).join('')
      : '<tr><td colspan="2" class="empty-row">No hay ventas registradas.</td></tr>';

  } catch (error) {
    showNotice(`No se pudieron cargar los reportes: ${error.message}`, 'error');
  }
}


function openCreateDialog() {
  if (!state.token && !$('#apiToken').value.trim()) {
    showNotice('Primero conecta con la API para cargar las marcas.', 'info');
    return;
  }
  $('#garmentForm').reset();
  $('#garmentMode').value = 'create';
  $('#garmentId').disabled = false;
  $('#dialogTitle').textContent = 'Nueva prenda';
  $('#saveGarmentButton').textContent = 'Guardar prenda';
  $('#garmentDialog').showModal();
}

function openEditDialog(garment) {
  $('#garmentMode').value = 'edit';
  $('#garmentId').value = garment._id;
  $('#garmentId').disabled = true;
  $('#garmentName').value = garment.nombre ?? '';
  $('#garmentPrice').value = garment.precio ?? '';
  $('#garmentStock').value = garment.stock ?? '';
  $('#garmentBrand').value = garment.id_marca ?? '';
  $('#dialogTitle').textContent = 'Editar prenda';
  $('#saveGarmentButton').textContent = 'Guardar cambios';
  $('#garmentDialog').showModal();
}

$('#connectionForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  state.apiUrl = apiBase();
  state.token = $('#apiToken').value.trim();
  sessionStorage.setItem('tiendaApiUrl', state.apiUrl);
  sessionStorage.setItem('tiendaApiToken', state.token);
  await loadData();
  await loadReports();
});

$('#newGarmentButton').addEventListener('click', openCreateDialog);
$('#refreshButton').addEventListener('click', loadData);
$('#loadReportsButton').addEventListener('click', loadReports);
$('#closeDialogButton').addEventListener('click', () => $('#garmentDialog').close());
$('#cancelDialogButton').addEventListener('click', () => $('#garmentDialog').close());

$('#garmentForm').addEventListener('submit', async (event) => {
  event.preventDefault();
  const mode = $('#garmentMode').value;
  const id = Number($('#garmentId').value);
  const garment = { nombre: $('#garmentName').value.trim(), precio: Number($('#garmentPrice').value), stock: Number($('#garmentStock').value), id_marca: Number($('#garmentBrand').value) };
  if (mode === 'create') garment._id = id;
  const button = $('#saveGarmentButton');
  button.disabled = true;
  try {
    await apiRequest(`/prendas${mode === 'edit' ? `/${encodeURIComponent(id)}` : ''}`, { method: mode === 'edit' ? 'PUT' : 'POST', body: JSON.stringify(garment) });
    $('#garmentDialog').close();
    await loadData();
    showNotice(mode === 'edit' ? 'La prenda se actualizó correctamente.' : 'La prenda se agregó correctamente.', 'success');
  } catch (error) {
    showNotice(error.message, 'error');
  } finally {
    button.disabled = false;
  }
});

$('#garmentsBody').addEventListener('click', async (event) => {
  const button = event.target.closest('button[data-action]');
  if (!button) return;
  const garment = state.garments.find((item) => String(item._id) === button.dataset.id);
  if (!garment) return;
  if (button.dataset.action === 'edit') {
    openEditDialog(garment);
    return;
  }
  if (!window.confirm(`¿Eliminar “${garment.nombre}” (ID ${garment._id})? Esta acción no se puede deshacer.`)) return;
  button.disabled = true;
  try {
    await apiRequest(`/prendas/${encodeURIComponent(garment._id)}`, { method: 'DELETE' });
    await loadData();
    showNotice('La prenda se eliminó correctamente.', 'success');
  } catch (error) {
    showNotice(error.message, 'error');
    button.disabled = false;
  }
});


if (state.token) {
  loadData();
  loadReports();
}

