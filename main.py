import os
from odbAccess import openOdb

# -*- coding: mbcs -*-
from part import *
from material import *
from section import *
from assembly import *
from step import *
from interaction import *
from load import *
from mesh import *
from optimization import *
from job import *
from sketch import *
from visualization import *
from connectorBehavior import *
import math
# theta = math.radians(5)
# t = 3.0	
# H = 42.0
# L = 42.0
# w = 1.0
BASE_DIR = os.getcwd()
CSV_DIR  = os.path.join(BASE_DIR, 'excel')
CSV_PATH = os.path.join(CSV_DIR, 'homogenization_results.csv')


def run_case(theta_deg, L, H, t, w, Es):
    model_name = 'Model_theta_%03d' % theta_deg

    if model_name in mdb.models.keys():
        del mdb.models[model_name]
    
    model = mdb.Model(name=model_name)
    
    jobX_name = 'Job_X_%03d' % theta_deg
    jobY_name = 'Job_Y_%03d' % theta_deg

    try:
        import math
        theta = math.radians(theta_deg)
        model.ConstrainedSketch(name='__profile__', sheetSize=300.0)
        model.sketches['__profile__'].Line(point1=(-10.0, H - L*math.sin(theta)), 
            point2=(0.0, H - L*math.sin(theta)))
        model.sketches['__profile__'].HorizontalConstraint(
            addUndoState=False, entity=
            model.sketches['__profile__'].geometry[2])
        model.sketches['__profile__'].Line(point1=(0.0, H - L*math.sin(theta)), point2=
            (0.0, H/2 - L*math.sin(theta) - t/(2*(math.cos(theta)))))
        model.sketches['__profile__'].VerticalConstraint(addUndoState=
            False, entity=model.sketches['__profile__'].geometry[3])
        model.sketches['__profile__'].PerpendicularConstraint(
            addUndoState=False, entity1=
            model.sketches['__profile__'].geometry[2], entity2=
            model.sketches['__profile__'].geometry[3])
        model.sketches['__profile__'].Line(point1=(0.0, H/2 - L*math.sin(theta) - t/(2*(math.cos(theta)))), point2=(
            L*math.cos(theta)-t/2, H/2 - t/(2*(math.cos(theta))) - t/2.0*math.tan(theta)))
        model.sketches['__profile__'].Line(point1=(L*math.cos(theta)-t/2, H/2 - t/(2*(math.cos(theta))) - t/2.0*math.tan(theta)), 
            point2=(L*math.cos(theta)-t/2, 0.0))
        model.sketches['__profile__'].VerticalConstraint(addUndoState=
            False, entity=model.sketches['__profile__'].geometry[5])
        model.sketches['__profile__'].Line(point1=(L*math.cos(theta)-t/2, 0.0), point2=
            (L*math.cos(theta), 0.0))
        model.sketches['__profile__'].HorizontalConstraint(
            addUndoState=False, entity=
            model.sketches['__profile__'].geometry[6])
        model.sketches['__profile__'].PerpendicularConstraint(
            addUndoState=False, entity1=
            model.sketches['__profile__'].geometry[5], entity2=
            model.sketches['__profile__'].geometry[6])
        model.sketches['__profile__'].Line(point1=(L*math.cos(theta), 0.0), point2=
            (L*math.cos(theta), -10.0))
        model.sketches['__profile__'].VerticalConstraint(addUndoState=
            False, entity=model.sketches['__profile__'].geometry[7])
        model.sketches['__profile__'].PerpendicularConstraint(
            addUndoState=False, entity1=
            model.sketches['__profile__'].geometry[6], entity2=
            model.sketches['__profile__'].geometry[7])
        model.sketches['__profile__'].Line(point1=(t/2, H - L*math.sin(theta)), point2=
            (t/2, H/2  - L*math.sin(theta) + t/(2*(math.cos(theta))) + t/2.0*math.tan(theta)))
        model.sketches['__profile__'].VerticalConstraint(addUndoState=
            False, entity=model.sketches['__profile__'].geometry[8])
        model.sketches['__profile__'].Line(point1=(t/2, H/2  - L*math.sin(theta) + t/(2*(math.cos(theta))) + t/2.0*math.tan(theta)), point2=(
            L*math.cos(theta), H/2 + t/(2*(math.cos(theta)))))

        model.sketches['__profile__'].copyMirror(mirrorLine=
            model.sketches['__profile__'].geometry[7], objectList=(
            model.sketches['__profile__'].geometry[3], 
            model.sketches['__profile__'].geometry[4], 
            model.sketches['__profile__'].geometry[5], 
            model.sketches['__profile__'].geometry[6], 
            model.sketches['__profile__'].geometry[8], 
            model.sketches['__profile__'].geometry[9]))
        model.sketches['__profile__'].copyMirror(mirrorLine=
            model.sketches['__profile__'].geometry[2], objectList=(
            model.sketches['__profile__'].geometry[3], 
            model.sketches['__profile__'].geometry[4], 
            model.sketches['__profile__'].geometry[5], 
            model.sketches['__profile__'].geometry[6], 
            model.sketches['__profile__'].geometry[8], 
            model.sketches['__profile__'].geometry[9], 
            model.sketches['__profile__'].geometry[10], 
            model.sketches['__profile__'].geometry[11], 
            model.sketches['__profile__'].geometry[12], 
            model.sketches['__profile__'].geometry[13], 
            model.sketches['__profile__'].geometry[14], 
            model.sketches['__profile__'].geometry[15]))
        model.sketches['__profile__'].delete(objectList=(
            model.sketches['__profile__'].geometry[7], 
            model.sketches['__profile__'].geometry[2]))
        model.Part(dimensionality=TWO_D_PLANAR, name='Part-1', type=
            DEFORMABLE_BODY)
        model.parts['Part-1'].BaseShell(sketch=
            model.sketches['__profile__'])
        del model.sketches['__profile__']
        model.rootAssembly.DatumCsysByDefault(CARTESIAN)
        model.rootAssembly.Instance(dependent=ON, name='Part-1-1', 
            part=model.parts['Part-1'])
        model.rootAssembly.LinearInstancePattern(direction1=(1.0, 0.0, 
            0.0), direction2=(0.0, 1.0, 0.0), instanceList=('Part-1-1', ), number1=8, 
            number2=8, spacing1 = 2*L*math.cos(theta), spacing2=2*(H - L*math.sin(theta)))
        model.rootAssembly.InstanceFromBooleanMerge(domain=GEOMETRY, 
            instances=(model.rootAssembly.instances['Part-1-1'], 
            model.rootAssembly.instances['Part-1-1-lin-1-2'], 
            model.rootAssembly.instances['Part-1-1-lin-1-3'], 
            model.rootAssembly.instances['Part-1-1-lin-1-4'], 
            model.rootAssembly.instances['Part-1-1-lin-1-5'], 
            model.rootAssembly.instances['Part-1-1-lin-1-6'], 
            model.rootAssembly.instances['Part-1-1-lin-1-7'], 
            model.rootAssembly.instances['Part-1-1-lin-1-8'], 
            model.rootAssembly.instances['Part-1-1-lin-2-1'], 
            model.rootAssembly.instances['Part-1-1-lin-2-2'], 
            model.rootAssembly.instances['Part-1-1-lin-2-3'], 
            model.rootAssembly.instances['Part-1-1-lin-2-4'], 
            model.rootAssembly.instances['Part-1-1-lin-2-5'], 
            model.rootAssembly.instances['Part-1-1-lin-2-6'], 
            model.rootAssembly.instances['Part-1-1-lin-2-7'], 
            model.rootAssembly.instances['Part-1-1-lin-2-8'], 
            model.rootAssembly.instances['Part-1-1-lin-3-1'], 
            model.rootAssembly.instances['Part-1-1-lin-3-2'], 
            model.rootAssembly.instances['Part-1-1-lin-3-3'], 
            model.rootAssembly.instances['Part-1-1-lin-3-4'], 
            model.rootAssembly.instances['Part-1-1-lin-3-5'], 
            model.rootAssembly.instances['Part-1-1-lin-3-6'], 
            model.rootAssembly.instances['Part-1-1-lin-3-7'], 
            model.rootAssembly.instances['Part-1-1-lin-3-8'], 
            model.rootAssembly.instances['Part-1-1-lin-4-1'], 
            model.rootAssembly.instances['Part-1-1-lin-4-2'], 
            model.rootAssembly.instances['Part-1-1-lin-4-3'], 
            model.rootAssembly.instances['Part-1-1-lin-4-4'], 
            model.rootAssembly.instances['Part-1-1-lin-4-5'], 
            model.rootAssembly.instances['Part-1-1-lin-4-6'], 
            model.rootAssembly.instances['Part-1-1-lin-4-7'], 
            model.rootAssembly.instances['Part-1-1-lin-4-8'], 
            model.rootAssembly.instances['Part-1-1-lin-5-1'], 
            model.rootAssembly.instances['Part-1-1-lin-5-2'], 
            model.rootAssembly.instances['Part-1-1-lin-5-3'], 
            model.rootAssembly.instances['Part-1-1-lin-5-4'], 
            model.rootAssembly.instances['Part-1-1-lin-5-5'], 
            model.rootAssembly.instances['Part-1-1-lin-5-6'], 
            model.rootAssembly.instances['Part-1-1-lin-5-7'], 
            model.rootAssembly.instances['Part-1-1-lin-5-8'], 
            model.rootAssembly.instances['Part-1-1-lin-6-1'], 
            model.rootAssembly.instances['Part-1-1-lin-6-2'], 
            model.rootAssembly.instances['Part-1-1-lin-6-3'], 
            model.rootAssembly.instances['Part-1-1-lin-6-4'], 
            model.rootAssembly.instances['Part-1-1-lin-6-5'], 
            model.rootAssembly.instances['Part-1-1-lin-6-6'], 
            model.rootAssembly.instances['Part-1-1-lin-6-7'], 
            model.rootAssembly.instances['Part-1-1-lin-6-8'], 
            model.rootAssembly.instances['Part-1-1-lin-7-1'], 
            model.rootAssembly.instances['Part-1-1-lin-7-2'], 
            model.rootAssembly.instances['Part-1-1-lin-7-3'], 
            model.rootAssembly.instances['Part-1-1-lin-7-4'], 
            model.rootAssembly.instances['Part-1-1-lin-7-5'], 
            model.rootAssembly.instances['Part-1-1-lin-7-6'], 
            model.rootAssembly.instances['Part-1-1-lin-7-7'], 
            model.rootAssembly.instances['Part-1-1-lin-7-8'], 
            model.rootAssembly.instances['Part-1-1-lin-8-1'], 
            model.rootAssembly.instances['Part-1-1-lin-8-2'], 
            model.rootAssembly.instances['Part-1-1-lin-8-3'], 
            model.rootAssembly.instances['Part-1-1-lin-8-4'], 
            model.rootAssembly.instances['Part-1-1-lin-8-5'], 
            model.rootAssembly.instances['Part-1-1-lin-8-6'], 
            model.rootAssembly.instances['Part-1-1-lin-8-7'], 
            model.rootAssembly.instances['Part-1-1-lin-8-8']), name=
            'Part-2', originalInstances=SUPPRESS)

        model.rootAssembly.regenerate()
        model.Material(name='Material-1')
        model.materials['Material-1'].Elastic(table=((210000.0, 0.3), 
            ))
        model.HomogeneousSolidSection(material='Material-1', name=
            'Section-1', thickness=w)
        model.parts['Part-2'].Set(faces=
            model.parts['Part-2'].faces.getSequenceFromMask(('[#1 ]', 
            ), ), name='Set-1')
        model.parts['Part-2'].SectionAssignment(offset=0.0, 
            offsetField='', offsetType=MIDDLE_SURFACE, region=
            model.parts['Part-2'].sets['Set-1'], sectionName=
            'Section-1', thicknessAssignment=FROM_SECTION)
        model.rootAssembly.regenerate()
        model.StaticStep(name='Step-1', previous='Initial')

        model = model
        assembly = model.rootAssembly
        instance = assembly.instances['Part-2-1']

        edges_x0 = instance.edges.getByBoundingBox(
            xMin=0.0, xMax=0.0, yMin=-1e6, yMax=1e6, zMin=-1e6, zMax=1e6)

        assembly.Set(edges=edges_x0, name='Set_X0')

        model.DisplacementBC(
            name='BC_X0',
            createStepName='Step-1',
            region=assembly.sets['Set_X0'],
            u1=0.0, u2=UNSET, u3=UNSET, ur1=UNSET, ur2=UNSET, ur3=UNSET, amplitude=UNSET,
            distributionType=UNIFORM,
            fieldName='',localCsys=None)

        edges_y0 = instance.edges.getByBoundingBox(
            yMin=0.0, yMax=0.0, xMin=-1e6, xMax=1e6, zMin=-1e6, zMax=1e6)

        assembly.Set(edges=edges_y0, name='Set_Y0')

        model.DisplacementBC(
            name='BC_Y0',
            createStepName='Step-1',
            region=assembly.sets['Set_Y0'],
            u1=UNSET,  u2=0.0, u3=UNSET, ur1=UNSET, ur2=UNSET, ur3=UNSET, amplitude=UNSET,
            distributionType=UNIFORM,
            fieldName='',localCsys=None)

        edges_xlim = instance.edges.getByBoundingBox(
            xMin=16*L*math.cos(theta), xMax=16*L*math.cos(theta),   # filter edges at x=xlim
            yMin=-1e6, yMax=1e6, zMin=-1e6, zMax=1e6)
        assembly.Set(edges=edges_xlim, name='Set_Xlim')
        model.DisplacementBC(
            name='BC_Xlim',
            createStepName='Step-1',
            region=assembly.sets['Set_Xlim'],
            u1=0.005*L*math.cos(theta), u2=UNSET, u3=UNSET, ur1=UNSET, ur2=UNSET, ur3=UNSET, amplitude=UNSET,
            distributionType=UNIFORM,
            fieldName='',localCsys=None)

        edges_ylim = instance.edges.getByBoundingBox(
            yMin=16*(H - L*math.sin(theta)), yMax=16*(H - L*math.sin(theta)), xMin=-1e6, xMax=1e6, zMin=-1e6, zMax=1e6)
        assembly.Set(edges=edges_ylim, name='Set_Ylim')
        model.DisplacementBC(
            name='BC_Ylim',
            createStepName='Step-1',
            region=assembly.sets['Set_Ylim'],
            u1=UNSET, u2=0.005*(H - L*math.sin(theta)), u3=UNSET, ur1=UNSET, ur2=UNSET, ur3=UNSET, amplitude=UNSET,
            distributionType=UNIFORM,
            fieldName='',localCsys=None)

        model.parts['Part-2'].seedPart(deviationFactor=0.1, 
            minSizeFactor=0.1, size=t/2)
        model.parts['Part-2'].generateMesh()
        model.rootAssembly.regenerate()
        # Save by shiva on 2025_08_23-13.12.32; build 2022 2021_09_15-23.27.30 176069

        # ==========================================================
        # POST-PROCESSING + JOB SUBMISSION (CORRECTED)
        # ==========================================================

        import os
        from odbAccess import openOdb
        import math

        # ----------------- PARAMETERS PRINT -----------------
        theta_deg = math.degrees(theta)

        print("===================================")
        print("PARAMETERS")
        print("theta (deg) =", theta_deg)
        print("t =", t)
        print("L =", L)
        print("H =", H)
        print("===================================")

        # ----------------- DIRECTORY SETUP -----------------
        base_dir = os.getcwd()
        files_dir = os.path.join(base_dir, "files")

        if not os.path.exists(files_dir):
            os.mkdir(files_dir)

        sim_name = "sim-%.2f-%.2f-%.2f-%.2f" % (theta_deg, t, L, H)
        sim_dir = os.path.join(files_dir, sim_name)

        if not os.path.exists(sim_dir):
            os.mkdir(sim_dir)

        # os.chdir(sim_dir)

        # ----------------- COMMON VALUES -----------------
        strain = 0.005
        Lx = 16.0 * L * math.cos(theta)
        Ly = 16.0 * (H - L * math.sin(theta))
        thickness = w

        model = model

        # ==================================================
        # COMMON DEFINITIONS (ONCE)
        # ==================================================
        eps11 = strain  # applied macroscopic strain in loading direction

        # ==================================================
        # LOAD CASE 1: X LOADING (RIGHT LOADED, TOP FREE)
        # ==================================================
        print(model.boundaryConditions.keys())
        model.boundaryConditions['BC_Ylim'].suppress()
        model.boundaryConditions['BC_Xlim'].resume()

        jobX = mdb.Job(
            name=jobX_name,
            model=model_name,
            numCpus=4,
            numDomains=4
        )
        jobX.submit()
        jobX.waitForCompletion()

        odb = openOdb(jobX_name + '.odb')
        frame = odb.steps['Step-1'].frames[-1]

        # ---- Node labels on boundaries (define ONCE) ----
        xlim_nodes = []
        for node_array in odb.rootAssembly.nodeSets['SET_XLIM'].nodes:
            for n in node_array:
                xlim_nodes.append(n.label)

        ylim_nodes = []
        for node_array in odb.rootAssembly.nodeSets['SET_YLIM'].nodes:
            for n in node_array:
                ylim_nodes.append(n.label)

        # ---- Reaction force in X (same direction as loading) ----
        RF = frame.fieldOutputs['RF']
        Fx = 0.0
        for v in RF.values:
            if v.nodeLabel in xlim_nodes:
                Fx += v.data[0]

        # ---- Average transverse displacement (Y on top) ----
        U = frame.fieldOutputs['U']
        Uy_sum = 0.0
        count = 0
        for v in U.values:
            if v.nodeLabel in ylim_nodes:
                Uy_sum += v.data[1]
                count += 1

        eps22 = (Uy_sum / count) / Ly

        # ---- Stress, modulus, Poisson ratio ----
        A_perp_x = Ly * thickness
        sigma11 = Fx / A_perp_x

        E11 = sigma11 / eps11
        nu12 = -eps22 / eps11

        odb.close()

        # ==================================================
        # LOAD CASE 2: Y LOADING (TOP LOADED, RIGHT FREE)
        # ==================================================
        print(model.boundaryConditions.keys())
        model.boundaryConditions['BC_Xlim'].suppress()
        model.boundaryConditions['BC_Ylim'].resume()

        jobY = mdb.Job(
            name=jobY_name,
            model=model_name,
            numCpus=4,
            numDomains=4
        )
        jobY.submit()
        jobY.waitForCompletion()

        odb = openOdb(jobY_name + '.odb')
        frame = odb.steps['Step-1'].frames[-1]

        # ---- Reaction force in Y (same direction as loading) ----
        RF = frame.fieldOutputs['RF']
        Fy = 0.0
        for v in RF.values:
            if v.nodeLabel in ylim_nodes:
                Fy += v.data[1]

        # ---- Average transverse displacement (X on right) ----
        U = frame.fieldOutputs['U']
        Ux_sum = 0.0
        count = 0
        for v in U.values:
            if v.nodeLabel in xlim_nodes:
                Ux_sum += v.data[0]
                count += 1

        eps11_t = (Ux_sum / count) / Lx

        # ---- Stress, modulus, Poisson ratio ----
        A_perp_y = Lx * thickness
        sigma22 = Fy / A_perp_y

        E22 = sigma22 / eps11
        nu21 = -eps11_t / eps11

        odb.close()

        # ----------------- FINAL PRINT -----------------
        print("===================================")
        print("RESULTS (HOMOGENIZED)")
        print("E11  =", E11)
        print("E22  =", E22)
        print("nu12 =", nu12)
        print("nu21 =", nu21)
        print("===================================")
        
        del mdb.models[model_name]
        
        return {
            'theta': theta_deg,
            'L': L,
            'H': H,
            't': t,
            'Es': Es,
            'E11': E11,
            'E22': E22,
            'nu12': nu12,
            'nu21': nu21
        }
        
    except Exception as e:
        print("FAILED at theta =", theta_deg, "reason:", str(e))
        return None
    
import csv

theta_list = range(1, 90)   # avoid 0 and 90 exactly
results = []

for theta_deg in theta_list:
    print("Running theta =", theta_deg)
    out = run_case(theta_deg, L=42, H=42, t=3, w=1.0, Es=210000.0)

    if out is not None:
        results.append(out)
        
print("sample result")
print(results[0])
file_exists = os.path.isfile(CSV_PATH)

with open(CSV_PATH, 'ab') as f:
    writer = csv.writer(f)

    # Write header only once
    if not file_exists:
        writer.writerow([
            'theta', 'L', 'H', 't', 'Es',
            'E11', 'E22', 'nu12', 'nu21'
        ])

    # Append results
    for r in results:
        writer.writerow([
            r['theta'],
            r['L'],
            r['H'],
            r['t'],
            r['Es'],
            r['E11'],
            r['E22'],
            r['nu12'],
            r['nu21']
        ])

