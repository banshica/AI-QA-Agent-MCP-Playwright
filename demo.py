#!/usr/bin/env python3
"""
Demo script showing AI QA Agent usage patterns.
"""

import json
from agents.planner import Planner
from agents.executor import Executor


def demo_1_simple_login():
    """Demo 1: Login to OrangeHRM"""
    print("\n" + "="*60)
    print("DEMO 1: Simple Login")
    print("="*60)
    
    planner = Planner()
    plan = planner.plan("Login as admin to OrangeHRM")
    
    print("\nGenerated Plan:")
    print(json.dumps(plan, indent=2))
    
    print("\nExecuting plan...")
    executor = Executor()
    result = executor.execute_plan(plan)
    
    print(f"\nExecution Status: {result['status']}")
    print(f"Steps Executed: {len(result['steps'])}")
    if result['errors']:
        print(f"Errors: {result['errors']}")


def demo_2_search_employee():
    """Demo 2: Search for employee"""
    print("\n" + "="*60)
    print("DEMO 2: Search Employee")
    print("="*60)
    
    planner = Planner()
    plan = planner.plan("Login and search employee Linda")
    
    print("\nGenerated Plan:")
    for i, step in enumerate(plan['steps'], 1):
        print(f"  {i}. {step['action']} - {step.get('selector', step.get('value', ''))}")
    
    print("\nExecuting plan...")
    executor = Executor()
    result = executor.execute_plan(plan)
    
    print(f"Execution Status: {result['status']}")


def demo_3_create_employee():
    """Demo 3: Create new employee"""
    print("\n" + "="*60)
    print("DEMO 3: Create Employee")
    print("="*60)
    
    planner = Planner()
    plan = planner.plan("Create a new employee")
    
    print("\nGenerated Plan with", len(plan['steps']), "steps:")
    for i, step in enumerate(plan['steps'], 1):
        action = step['action']
        details = step.get('selector', step.get('value', ''))
        print(f"  {i}. {action}: {details}")


def demo_4_custom_request():
    """Demo 4: Custom test request"""
    print("\n" + "="*60)
    print("DEMO 4: Custom Request")
    print("="*60)
    
    request = "Login and verify dashboard appears"
    
    planner = Planner()
    plan = planner.plan(request)
    
    print(f"\nRequest: {request}")
    print(f"\nGenerated {len(plan['steps'])} steps")
    print("\nPlan Preview:")
    print(json.dumps(plan, indent=2)[:500] + "...")


if __name__ == "__main__":
    print("\n" + "╔" + "="*58 + "╗")
    print("║" + " "*58 + "║")
    print("║" + "  AI QA Agent Demo - Natural Language to Test Automation  ".center(58) + "║")
    print("║" + " "*58 + "║")
    print("╚" + "="*58 + "╝")
    
    try:
        demo_1_simple_login()
    except Exception as e:
        print(f"Demo 1 note: Browser automation demo - {str(e)[:100]}")
    
    demo_2_search_employee()
    demo_3_create_employee()
    demo_4_custom_request()
    
    print("\n" + "="*60)
    print("All demos completed!")
    print("Check 'reports/' and 'screenshots/' directories for outputs")
    print("="*60 + "\n")
