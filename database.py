# database.py

DEPARTMENTS = [
    "Revenue", 
    "Panchayat Raj", 
    "Municipal Administration", 
    "Agriculture",
    "Education", 
    "Health", 
    "Home/Police", 
    "Electricity", 
    "Water Supply",
    "Transport", 
    "Civil Supplies", 
    "Social Welfare", 
    "Forest", 
    "Labor", 
    "Tourism"
]

OFFICER_REGISTRY = {
    "Revenue": {
        "officer": "B. Narayana",
        "rank": "Tahsildar",
        "id": "REV-001",
        "status": "Active",
        "email": "tah.hyd@telangana.gov.in"
    },
    "Panchayat Raj": {
        "officer": "K. Srilatha",
        "rank": "District Panchayat Officer",
        "id": "PR-502",
        "status": "Active",
        "email": "dpo.sec@telangana.gov.in"
    },
    "Municipal Administration": {
        "officer": "M. Sanjay",
        "rank": "Municipal Commissioner",
        "id": "MA-303",
        "status": "Active",
        "email": "comm.ghmc@telangana.gov.in"
    },
    "Agriculture": {
        "officer": "Dr. P. Venkat",
        "rank": "Assistant Director of Agriculture",
        "id": "AGR-101",
        "status": "Active",
        "email": "ad.agri@telangana.gov.in"
    },
    "Education": {
        "officer": "Smt. V. Geetha",
        "rank": "District Education Officer (DEO)",
        "id": "EDU-909",
        "status": "Active",
        "email": "deo.hyd@telangana.gov.in"
    },
    "Health": {
        "officer": "Dr. R. Kumar",
        "rank": "District Medical & Health Officer",
        "id": "HLT-105",
        "status": "On Leave",  # Will trigger Escalation logic
        "email": "dmho.hyd@telangana.gov.in"
    },
    "Home/Police": {
        "officer": "Ch. Vikram Reddy",
        "rank": "Circle Inspector",
        "id": "POL-777",
        "status": "Active",
        "email": "ci.ps@tspolice.gov.in"
    },
    "Electricity": {
        "officer": "A. Ramesh Rao",
        "rank": "Divisional Engineer (TSSPDCL)",
        "id": "ELE-401",
        "status": "Active",
        "email": "de.ele@tsspdcl.com"
    },
    "Water Supply": {
        "officer": "Saritha V.",
        "rank": "Assistant Engineer (HMWSSB)",
        "id": "WTR-202",
        "status": "Active",
        "email": "ae.water@hmwssb.in"
    },
    "Transport": {
        "officer": "G. Mohan",
        "rank": "Regional Transport Officer (RTO)",
        "id": "TRN-606",
        "status": "On Leave", # Will trigger Escalation logic
        "email": "rto.hyd@transport.ts.gov.in"
    },
    "Civil Supplies": {
        "officer": "T. Rajeshwari",
        "rank": "District Supply Officer",
        "id": "CIV-404",
        "status": "Active",
        "email": "dso.supply@telangana.gov.in"
    },
    "Social Welfare": {
        "officer": "K. Anjali",
        "rank": "Joint Director",
        "id": "SW-808",
        "status": "Active",
        "email": "jd.sw@telangana.gov.in"
    },
    "Forest": {
        "officer": "S. David",
        "rank": "Forest Range Officer",
        "id": "FOR-333",
        "status": "Active",
        "email": "fro.forest@telangana.gov.in"
    },
    "Labor": {
        "officer": "L. Shanker",
        "rank": "Assistant Labor Commissioner",
        "id": "LAB-111",
        "status": "Active",
        "email": "alc.labor@telangana.gov.in"
    },
    "Tourism": {
        "officer": "P. Meena",
        "rank": "Regional Director",
        "id": "TSR-222",
        "status": "Active",
        "email": "rd.tourism@tstourism.in"
    }
}