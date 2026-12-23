"""Case assignments of the analyst-derived tables of the paper (Tables 7, 9, 10 and 11) and of the
source and mechanism lists of Sections 6.2.2 and 6.2.3.

These tables list, for each category, the exemplars that the authors assigned to it after reading the
characterisation answers. The scripts take the assignments as input and show, for every assigned case,
the text of the exemplar that supports it.
"""
DOMAINS = ["Automotive", "IT/Cloud", "Robotics", "Healthcare", "Smart City", "Aerospace"]

# Table 7 - affected quality dimensions
TABLE7 = {
    "Safety": ["CS6", "CS9", "CS11", "CS12", "CS16", "CS17", "CS18"],
    "Performance": ["CS1", "CS3", "CS8", "CS18"],
    "Reliability & Availability": ["CS2", "CS9", "CS13", "CS15"],
    "Mission Success": ["CS5", "CS11", "CS12"],
    "Human Factors & Trust": ["CS5", "CS17"],
    "Resource Efficiency / Cost": ["CS1", "CS3", "CS9", "CS13", "CS18"],
}

# Table 9 - applicability conditions
TABLE9 = {
    "Architectural Assumptions": ["CS1", "CS12", "CS13", "CS15"],
    "Infrastructure Requirements": ["CS2", "CS11", "CS12"],
    "Observability Requirements": ["CS11", "CS12", "CS16", "CS18"],
    "Model Availability": ["CS5", "CS16"],
    "Adaptation Capability": ["CS5", "CS13", "CS16", "CS18"],
    "Operational Scope": ["CS4", "CS7", "CS13"],
}

# Table 10 - lifecycle activities
TABLE10 = {
    "Modeling": ["CS5", "CS13", "CS15", "CS16"],
    "Analysis & Verification": ["CS1", "CS5", "CS13", "CS15", "CS16"],
    "Monitoring": ["CS1", "CS2", "CS4", "CS7", "CS9", "CS11", "CS12", "CS15", "CS18"],
    "Runtime Decision-Making": ["CS5", "CS11", "CS12", "CS13", "CS16", "CS18"],
    "Mitigation & Adaptation": ["CS1", "CS2", "CS4", "CS5", "CS7", "CS11", "CS12", "CS13", "CS15", "CS16", "CS18"],
}

# Table 11 - trade-offs
TABLE11 = {
    "Robustness vs Resource Consumption": ["CS1", "CS2", "CS12", "CS13"],
    "Safety vs Performance": ["CS12", "CS16", "CS18"],
    "Responsiveness vs Stability": ["CS1", "CS13", "CS16"],
    "Autonomy vs Assurance": ["CS5", "CS15"],
    "Sensitivity vs False Positives": ["CS11"],
}

# Section 6.2.2 - kinds of uncertainty source, grouped by source category
SOURCES_622 = {
    "Environment": {
        "workload variation": ["CS3", "CS8", "CS10"],
        "network disruptions and communication failures": ["CS1", "CS13"],
        "physical disturbances": ["CS18"],
        "human behavior": ["CS5", "CS17"],
        "traffic conditions": ["CS6", "CS16"],
        "changing operational contexts": ["CS4", "CS7"],
    },
    "Resources": {
        "computational resources": ["CS8", "CS18"],
        "communication infrastructure": ["CS1", "CS2", "CS11"],
        "energy availability": ["CS12", "CS18"],
        "sensing infrastructure": ["CS5", "CS11", "CS12"],
        "actuator behavior": ["CS16", "CS18"],
    },
    "Model": {
        "abstractions and assumptions in formal models": ["CS5", "CS16"],
        "estimation and prediction processes": ["CS3", "CS5"],
        "digital twins": ["CS15"],
        "machine-learning components": ["CS5", "CS6", "CS9"],
        "system representations": ["CS18"],
    },
    "Adaptation functions": {
        "planning, configuration selection, runtime decision-making and control policies":
            ["CS1", "CS3", "CS9", "CS13", "CS16", "CS18"],
    },
    "Goals": {
        "competing objectives (safety, performance, reliability, cost, efficiency)": ["CS3", "CS9", "CS13", "CS18"],
    },
}

# Section 6.2.3 - recurring causal mechanisms
MECHANISMS_623 = {
    "Propagation": ["CS1", "CS13", "CS15", "CS18"],
    "Amplification": ["CS5", "CS11", "CS16", "CS18"],
    "Dominance": ["CS2", "CS5", "CS12", "CS15"],
    "Trade-off / conflict": ["CS1", "CS13", "CS16", "CS17"],
}
