from fastapi import APIRouter

companies = [
    {
        "id": 1,
        "company_name": "Apex Logistics",
        "branches": 12,
        "contact_name": "Ananya Sharma",
    },
    {
        "id": 2,
        "company_name": "BlueWave Tech",
        "branches": 8,
        "contact_name": "Vikram Malhotra",
    },
    {
        "id": 3,
        "company_name": "Crestline Foods",
        "branches": 24,
        "contact_name": "Priya Nair",
    },
    {
        "id": 4,
        "company_name": "Delta Retail",
        "branches": 45,
        "contact_name": "Rohan Deshmukh",
    },
    {
        "id": 5,
        "company_name": "Echo Systems",
        "branches": 6,
        "contact_name": "Meera Krishnan",
    },
    {
        "id": 6,
        "company_name": "Fusion Energy",
        "branches": 19,
        "contact_name": "Arjun Chatterjee",
    },
    {
        "id": 7,
        "company_name": "GreenLeaf Mart",
        "branches": 33,
        "contact_name": "Siddharth Joshi",
    },
    {
        "id": 8,
        "company_name": "Horizon Media",
        "branches": 5,
        "contact_name": "Kavita Reddy",
    },
    {
        "id": 9,
        "company_name": "Ironclad Steel",
        "branches": 14,
        "contact_name": "Nikhil Verma",
    },
    {
        "id": 10,
        "company_name": "Jade Financials",
        "branches": 29,
        "contact_name": "Deepika Menon",
    },
]


companies_router = APIRouter(tags=["companies"], prefix="/companies")


@companies_router.get("/")
def get_all_companies():
    return companies


@companies_router.get("/{id}")
def get_company_by_id(id):
    for company in companies:
        my_id = company["id"]
        if my_id == int(id):
            return company
    return {"message": "no companies found"}
