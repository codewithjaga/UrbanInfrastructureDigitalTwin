
from owlready2 import *
import types

# 🔹 LOAD YOUR ONTOLOGY (CHANGE FILE NAME IF NEEDED)
onto = get_ontology("D:/Dr.V.BHUVANESWARI/MAJORPROJECT/ontologyautomation.owl").load()

# -------------------------------
# 🔹 SAFE CLASS CREATION FUNCTION
# -------------------------------
def get_or_create_class(name):
    cls = onto.search_one(iri="*" + name)
    if cls is None:
        with onto:
            cls = types.new_class(name, (Thing,))
    return cls

# -------------------------------
# 🔹 SAFE OBJECT PROPERTY CREATION
# -------------------------------
def get_or_create_object_property(name, domain=None, range_=None):
    prop = onto.search_one(iri="*" + name)
    if prop is None:
        with onto:
            prop = types.new_class(name, (ObjectProperty,))
            if domain:
                prop.domain = [domain]
            if range_:
                prop.range = [range_]
    return prop

# -------------------------------
# 🔹 SAFE DATA PROPERTY CREATION
# -------------------------------
def get_or_create_data_property(name, domain=None, range_=None):
    prop = onto.search_one(iri="*" + name)
    if prop is None:
        with onto:
            prop = types.new_class(name, (DataProperty,))
            if domain:
                prop.domain = [domain]
            if range_:
                prop.range = [range_]
    return prop

# -------------------------------
# 🔹 CREATE CLASSES
# -------------------------------
Department = get_or_create_class("Department")
Tender = get_or_create_class("Tender")
Contract = get_or_create_class("Contract")
Contractor = get_or_create_class("Contractor")
WorkOrder = get_or_create_class("WorkOrder")
MaintenanceRecord = get_or_create_class("MaintenanceRecord")
WaterPipeline = get_or_create_class("WaterPipeline")
PipeSegment = get_or_create_class("PipeSegment")

# -------------------------------
# 🔹 CREATE OBJECT PROPERTIES
# -------------------------------
hasTender = get_or_create_object_property("hasTender", WaterPipeline, Tender)
hasContract = get_or_create_object_property("hasContract", Tender, Contract)
awardedTo = get_or_create_object_property("awardedTo", Contract, Contractor)
executes = get_or_create_object_property("executes", Contractor, WorkOrder)
workOn = get_or_create_object_property("workOn", WorkOrder, PipeSegment)
performedBy = get_or_create_object_property("performedBy", MaintenanceRecord, Contractor)
fixes = get_or_create_object_property("fixes", MaintenanceRecord, PipeSegment)

# -------------------------------
# 🔹 CREATE DATA PROPERTIES
# -------------------------------
hasTenderNo = get_or_create_data_property("hasTenderNo", Tender, str)
hasTenderAmount = get_or_create_data_property("hasTenderAmount", Tender, float)
hasCompanyName = get_or_create_data_property("hasCompanyName", Contractor, str)
hasExperienceYears = get_or_create_data_property("hasExperienceYears", Contractor, int)
hasRepairType = get_or_create_data_property("hasRepairType", MaintenanceRecord, str)
hasRepairCost = get_or_create_data_property("hasRepairCost", MaintenanceRecord, float)

# -------------------------------
# 🔹 CREATE REAL INSTANCES
# -------------------------------
with onto:

    # Department
    dept = Department("Salem_Corporation_WaterDept")

    # Tender
    tender = Tender("Tender_SW_2024_001")
    tender.hasTenderNo = ["SWM_WATER_2024_001"]
    tender.hasTenderAmount = [7500000]

    # Contract
    contract = Contract("Contract_SW_001")
    tender.hasContract.append(contract)

    # Contractor
    contractor = Contractor("Kaveri_Infrastructure_Ltd")
    contractor.hasCompanyName = ["Kaveri Infrastructure Ltd"]
    contractor.hasExperienceYears = [12]

    contract.awardedTo.append(contractor)

    # Work Order
    work = WorkOrder("WorkOrder_AnnaSalai_Repair")
    contractor.executes.append(work)

    # 🔹 Find your PipeSegment (IMPORTANT)
    pipe = onto.search_one(iri="*PipeSeg_AnnaSalai_1")

    if pipe:
        work.workOn.append(pipe)

        # Maintenance
        maintenance = MaintenanceRecord("Maintenance_AnnaSalai_2024")
        maintenance.hasRepairType = ["Leak Fixing"]
        maintenance.hasRepairCost = [25000]

        maintenance.performedBy.append(contractor)
        maintenance.fixes.append(pipe)

    # 🔹 Link pipeline to tender
    pipeline = onto.search_one(iri="*Pipeline_Swarnapuri_Main")

    if pipeline:
        pipeline.hasTender.append(tender)

# -------------------------------
# 🔹 SAVE ONTOLOGY
# -------------------------------
onto.save(file="D:/Dr.V.BHUVANESWARI/MAJORPROJECT/final_smart_city.owl")

# 🔥 ADD THIS LINE
onto.save(file="D:/Dr.V.BHUVANESWARI/MAJORPROJECT/final_smart_city.rdf", format="rdfxml")

print("✅ FULL ADMINISTRATION SYSTEM CREATED SUCCESSFULLY")