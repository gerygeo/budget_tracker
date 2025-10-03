## Requirements
# Requirements Summary

## Item Management
- Users can **create**, **list**, **update**, and **delete** items.
- Each **Item** includes:
  - `name` (string)
  - `date` (date)
  - `price` (cost, numeric)
  - Assigned **category** (e.g., food, transport, entertainment).

## Recurring Items
- Support marking items as **recurring** on a:
  - Weekly basis
  - Monthly basis
- Recurring items are **auto-added** on creation for the same date of each week/month.

## Budget and Totals
- Users can view **total spending per category** over:
  - Daily periods
  - Weekly periods
  - Monthly periods
- Users can see **total spending** for:
  - A single day
  - A full week
  - A full month
- Users can set **budgets** for:
  - Daily budgets
  - Weekly budgets
  - Monthly budgets
- Users can see **remaining money** for the current day, week or month.
- The system alerts users if a new item **exceeds the remaining weekly or monthly budget**.

## Filtering
- Users can **filter items** by:
  - Date range
  - Category
  - Price range
  - Text search (e.g., by item name)

## Pagination
- Item lists support **pagination** for better performance and usability.
- A page number and total number of pages are shown
- Support flipping through pages one by one (prev/ next)
- Support jumping to a specific page

---

## 📦 **Item Endpoints**

### `GET /items`

Returns a paginated list of items.
Supports optional filters: `start`, `end`, `category`, `q`, `sort_by`, `sort_order`.

**Query Parameters:**

* `start`, `end`: Date range filter
* `category`: Category name
* `q`: Search query (matches name/description)
* `sort_by`: `date` (default), `price`, etc.
* `sort_order`: `asc` (default) or `desc`

**Example Response:**

```json
{
  "total": 124,
  "items": [
    {
      "id": "abc123",
      "name": "Coffee Beans",
      "description": "Organic beans from Peru",
      "price": 12.50,
      "date": "2025-07-03",
      "category": "food",
      "recurring_id": null,
      "tags": ["coffee", "morning"],
      "deleted": false,
      "createdBy": "user_1",
      "createDate": "2025-07-03T10:15:00Z",
      "updatedBy": "user_1",
      "updateDate": "2025-07-03T10:15:00Z"
    }
  ]
}
```


#### Pagination

**Pagination Parameters:**

| Parameter   | Type    | Description                                | Default |
|-------------|---------|--------------------------------------------|---------|
| `page`      | integer | Page number to retrieve (1-based)          | 1       |
| `page_size` | integer | Number of items per page                   | 20      |


**Pagination Approach:**
- `page` and `page_size` parameters specify which page and how many items per page.
- Example: `GET /items?page=2&page_size=25` returns items 26-50.

**Example Request:**
* Go to page 3
```http
GET /items?page=3&page_size=10
```
**Example Response:**
```json
{
  "total": 124,
  "page": 3,
  "page_size": 10,
  "total_pages": 13,
  "items": [
    {
      "id": "item51",
      "name": "Coffee Mug",
      ...
    }
    // 10 items here
  ]
}
```

* Go to next if current page is 2
```http
GET /items?page=3&page_size=10
```

* Go to previous if current page is 2
```http
GET /items?page=1&page_size=10
```

---

### `GET /items/{id}`

Returns a specific item by its ID.

---

### `POST /items`

Creates a new item.

**Request Body:**

```json
{
  "name": "Groceries",
  "description": "Weekly food supplies",
  "price": 55.00,
  "date": "2025-07-14",
  "category": "food",
  "tags": ["weekly", "supermarket"]
}
```

**Response:**

```json
{
  "status": "success",
  "over_budget": true,
  "budget_remaining": -15.50
}
```

---

### `POST /items/recurring`

Creates recurring items.

**Option 1: With start & end date**

```json
{
  "start_date": "2025-07-01",
  "end_date": "2025-08-01",
  "type": "monthly"
}
```

**Option 2: With number of occurrences**

```json
{
  "start_date": "2025-07-01",
  "number_of_occurrences": 3,
  "type": "weekly"
}
```

> 📝 Monthly items recur on the same day of the month (e.g. 15th). If the day doesn’t exist in a given month (e.g. Feb 30), the recurrence falls on the last valid day.

**Response:**

```json
{
  "status": "success",
  "over_budget": true,
  "budget_remaining": -15.50
}
```

---

### `PUT /items/{id}`

Full update of an item.

### `PATCH /items/{id}`

Partial update of an item.

### `DELETE /items/{id}`

Soft-deletes the item.

---

## 🔖 **Items Schema**

```json
{
  "id": "string",
  "name": "string",
  "description": "string",
  "price": 0.0,
  "date": "YYYY-MM-DD",
  "category": "string",
  "recurring_id": "string | null",
  "tags": ["string"],
  "deleted": false,
  "createdBy": "string",
  "createDate": "timestamp",
  "updatedBy": "string",
  "updateDate": "timestamp"
}
```

---

## 🗂️ **Category Endpoints**

### `GET /categories`

List all categories.

### `GET /category/{id}`

Get category by ID.

### `POST /category`

Add a new category.

### `PATCH /category/{id}`

Update a category.

### `DELETE /category/{id}`

Delete a category.

---

### 🧩 **Category Schema**

```json
{
  "id": "string",
  "name": "string",
  "description": "string",
  "deleted": false,
  "createdBy": "string",
  "createDate": "timestamp",
  "updatedBy": "string",
  "updateDate": "timestamp"
}
```

---

## 💰 **Budget Endpoints**

### `GET /budgets`

List budgets. Optional filter: `type=weekly`.

### `GET /budgets/current`

Returns the currently active budget.

### `PATCH /budget/{id}`

Update a budget.

---

### 💼 **Budget Schema**

```json
{
  "id": "string",
  "type": "weekly | monthly",
  "amount": 100.00,
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD | null",
  "deleted": false,
  "createdBy": "string",
  "createDate": "timestamp",
  "updatedBy": "string",
  "updateDate": "timestamp"
}
```

---

## 📊 **Summary Endpoints**

### `GET /summary?...`

Filters:

* `start`, `end`: date range
* `period`: `daily`, `weekly`, `monthly`, `all` (default)
* `category`: filter by category
* `tags`: comma-separated tags
* `match_all_tags`: `true` (AND) or `false` (OR, default)
* `group_by`: `tag` or `category` or both

### Other Shortcuts:

* `/summary/today`
* `/summary/yesterday`
* `/summary/last7days`
* `/summary/last30days`
* `/summary/thisweek`
* `/summary/lastweek`
* `/summary/lasttwoweeks`
* `/summary/thismonth`
* `/summary/lastmonth`
* `/summary/{month}` — e.g., `July`, `June`

---

### 📈 Summary Response Format

```json
{
  "range": {
    "start": "2025-07-01",
    "end": "2025-07-15"
  },
  "budget_for_period": 200.00,
  "total_spend_for_period": 215.50,
  "balance_for_period": -15.50,
  "daily": [
    {
      "date": "2025-07-01",
      "budget": 10.00,
      "total_spend": 12.00,
      "balance": -2.00
    },
    {
      "date": "2025-07-02",
      "budget": 10.00,
      "total_spend": 9.00,
      "balance": 1.00
    },
    {
      "date": "2025-07-03",
      ...
    },...

  ],
  "weekly": [
    {
      "start_date": "2025-07-01",
      "end_date": "2025-07-06",
      "budget": 60.00,
      "total_spend": 80.00,
      "balance": -20.00
    },
    {
      "start_date": "2025-07-07",
      "end_date": "2025-07-13",
      "budget": 70.00,
      "total_spend": 80.00,
      "balance": -10.00
    },
    {
      "start_date": "2025-07-13",
      "end_date": "2025-07-15",
      "budget": 20.00,
      "total_spend": 0.00,
      "balance": 20.00
    },

  ],
  "monthly": [
    {
      "start_date": "2025-07-01",
      "end_date": "2025-07-31",
      "budget": 300.00,
      "total_spend": 215.50,
      "balance": 75.00
    }
  ]
}
```

---

### 🧮 Grouped Summary Example

```json
{
  "grouped_summary": {
    "holiday": {
      "total_spend": 100.0,
      "budget": 120.0
    },
    "work": {
      "total_spend": 80.0,
      "budget": 100.0
    }
  }
}
```

---

## 🔜 Future Enhancements

* Export data to CSV or JSON
* Import data for backup or migration

