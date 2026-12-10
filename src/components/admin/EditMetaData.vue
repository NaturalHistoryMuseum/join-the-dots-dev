<template>
  <OverlayMessage />
  <p>
    This page allows you to edit metadata - this is a simple editor and
    <strong>should only be used for small wording changes</strong>. Any larger
    changes (e.g. structural changes) must be done by a developer — please reach
    out to jointhedots@nhm.ac.uk with details of the change you want to make.
  </p>
  <p>
    <strong>Warning:</strong> All changes will affect all units immediately and
    will affect all historical data.
  </p>
  <div class="tables-btns">
    <div v-for="table in data_tables" :key="table.table">
      <zoa-button
        :label="table.table"
        :kind="
          table.group == 'ranks'
            ? 'alt'
            : table.group == 'sections'
              ? 'primary'
              : 'normal'
        "
        :class="table.group"
        @click="handleTableChange(table)"
      >
        {{ table.table }}
      </zoa-button>
    </div>
  </div>
  <div class="save-btn-cont" v-if="changes.length">
    <h2>Changes:</h2>
    <zoa-button
      class="save-btn"
      label="Save All Changes"
      @click="saveChanges"
    />
  </div>
  <div v-for="change in changes" :key="change.row[change.field]">
    <div class="change-row">
      <p>
        Table: {{ change.table }} | Row ID:
        {{ change.row[selected_table.table + '_id'] }} | Field:
        {{ change.field }} | Value: {{ change.value }}
      </p>
      <zoa-button
        class="delete-btn"
        label="Remove Change"
        @click="removeChange(change)"
      />
    </div>
  </div>
  <div v-if="selected_table">
    <h2>Table: {{ selected_table.table }}</h2>
    <b-pagination
      v-model="current_page"
      :total-rows="selected_table_data.length"
      :per-page="per_page"
      aria-controls="unit-table"
      class="customPagination"
    ></b-pagination>
    <b-table
      id="unit-table"
      class="unit-table"
      striped
      hover
      responsive
      :items="paginatedData"
      :fields="tableFields"
      :busy="loading"
      v-if="tableFields && paginatedData.length > 0"
    >
      <template
        v-for="field in tableFields"
        #[`cell(${field.key})`]="row"
        :key="field.key"
      >
        <textarea
          v-if="field.type === 'textarea' && !field.key.endsWith('_id')"
          class="text-area"
          rows="7"
          v-model="row.item[field.key]"
          @change="handleChange(row.item, field.key)"
        ></textarea>
        <zoa-input
          v-model="row.item[field.key]"
          :zoa-type="field.type"
          labelPosition="none"
          v-else-if="
            field.key !== selected_table.table + '_id' &&
            !field.key.endsWith('_id')
          "
          @change="handleChange(row.item, field.key)"
        />

        <div v-else>
          {{ row.item[field.key] }}
        </div>
      </template>
    </b-table>
  </div>
</template>

<script>
import api from '@/services/api';
import { getGeneric } from '@/services/dataService';
import { useMessagesStore } from '@/stores/messages';
import OverlayMessage from '../OverlayMessage.vue';

export default {
  name: 'EditMetaData',
  components: { OverlayMessage },
  data() {
    return {
      selected_table: null,
      selected_table_data: null,
      changes: [],
      current_page: 1,
      per_page: 100,
      loading: false,
      data_tables: [
        { table: 'rank', get_url: 'all-rank', group: 'ranks' },
        { table: 'criterion', get_url: 'criterion', group: 'ranks' },
        { table: 'category', get_url: 'all-category', group: 'ranks' },
        { table: 'section', get_url: 'sections', group: 'sections' },
        { table: 'division', get_url: 'all-divisions', group: 'sections' },
        { table: 'department', get_url: 'all-department', group: 'sections' },
        {
          table: 'geological_time_period',
          get_url: 'all-geological-time-period',
          group: '',
        },
        {
          table: 'geographic_origin',
          get_url: 'all-geographic-origin',
          group: '',
        },
        {
          table: 'library_and_archives_function',
          get_url: 'all-lib-function',
          group: '',
        },
        { table: 'storage_container', get_url: 'container-data', group: '' },
        {
          table: 'curatorial_unit_definition',
          get_url: 'all-curatorial-definition',
          group: 'curatorial_unit_definition',
        },
        {
          table: 'bibliographic_level',
          get_url: 'all-bibliographic-level',
          group: '',
        },
        { table: 'item_type', get_url: 'all-item-type', group: '' },
        {
          table: 'preservation_method',
          get_url: 'all-preservation-method',
          group: '',
        },
        { table: 'taxon', get_url: 'all-taxon', group: '' },
        {
          table: 'storage_room',
          get_url: 'all-storage-rooms',
          group: 'storage_room',
        },
        { table: 'floor', get_url: 'all-floor', group: 'storage_room' },
        { table: 'building', get_url: 'all-building', group: 'storage_room' },
        { table: 'site', get_url: 'all-site', group: 'storage_room' },
      ],
    };
  },
  setup() {
    const store = useMessagesStore();
    return { store };
  },
  created() {},
  methods: {
    handleTableChange(table) {
      if (this.selected_table == table) return;
      this.selected_table = table;
      this.getTableData();
    },
    async getTableData() {
      this.loading = true;
      this.selected_table_data = [];
      const resp = await getGeneric(this.selected_table.get_url);
      this.selected_table_data = resp;
      this.current_page = 1;
      this.loading = false;
    },
    handleChange(row, field_key) {
      let new_change = {
        row: row,
        field: field_key,
        value: row[field_key],
        table: this.selected_table.table,
      };
      let old_changes = this.changes.filter((change) => {
        return (
          change.row[this.selected_table.table + '_id'] ==
            row[this.selected_table.table + '_id'] &&
          change.field == field_key &&
          this.selected_table.table == change.table
        );
      });
      if (old_changes.length > 0) {
        let index = this.changes.indexOf(old_changes[0]);
        this.changes[index] = new_change;
      } else {
        this.changes.push(new_change);
      }
    },
    async saveChanges() {
      const resp = await api.post('admin/update-metadata', this.changes, {
        headers: {
          'Content-Type': 'application/json',
        },
        withCredentials: true,
      });
      this.store.handleChangeResponse(resp.data);
      if (resp.data.success) {
        this.changes = [];
        this.getTableData();
      }
    },
    removeChange(change) {
      let index = this.changes.indexOf(change);
      if (index > -1) {
        this.changes.splice(index, 1);
      }
      this.getTableData();
    },
  },
  computed: {
    tableFields() {
      let fields = [];
      if (this.selected_table_data && this.selected_table_data.length > 0) {
        let item = this.selected_table_data[0];
        Object.keys(item).forEach((key) => {
          // Add the type of the field based on data type
          let type = null;
          if (
            this.selected_table_data.filter(
              (t) => typeof t[key] === 'string' && t[key].length > 225,
            ).length > 0
          ) {
            type = 'textarea';
          } else if (
            this.selected_table_data.filter(
              (t) => typeof t[key] === 'string' && t[key].length <= 225,
            ).length > 0
          ) {
            type = 'textbox';
          } else if (
            this.selected_table_data.filter((t) => typeof t[key] === 'number')
              .length > 0
          ) {
            type = 'number';
          }

          // Exclude dropdown keys
          if (key !== 'label' && key !== 'value') {
            fields.push({ key: key, label: key, type: type });
          }
        });
      }
      return fields;
    },
    paginatedData() {
      const start = (this.current_page - 1) * this.per_page;
      const end = start + this.per_page;
      // Paginate only filtered data
      return this.selected_table_data.slice(start, end);
    },
  },
};
</script>

<style>
.tables-btns {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.storage_room {
  background-color: var(--secondary-col) !important;
  border-color: var(--secondary-col) !important;
  color: white !important;
}

.change-row {
  display: flex;
  align-content: flex-start;
  justify-content: space-between;
  flex-direction: row;
  align-items: center;
  margin-top: 1rem;
}

.save-btn-cont {
  display: flex;
  justify-content: space-between;
  margin-bottom: 1rem;
}

.delete-btn {
  border: 2px solid #fa3608 !important;
  background-color: #feeae6 !important;
}
</style>
