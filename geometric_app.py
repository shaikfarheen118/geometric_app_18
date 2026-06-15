import streamlit as st
import time
def triangle_perimeter(a,b,c):
    return a+b+c

def triangle_area(a,b,c):
    s=(a+b+c)/2
    area=(s*(s*a)*(s-b)*(s-c))**(1/2)
    return area

def square_perimeter(side):
    return 4*side

def square_area(area):
    return area*2

def rectangle_perimeter(l,b):
    return 2*(l+b)

def rectangle_area(l,b):
    return l*b

def circle_perimeter(r):
    return 2*(22/7)*r

def circle_area(r):
    return (22/7)*(r**2)


## 3d objects

def cone_tsa(r,l):
    return ((22/7)*r*(r+1))

def cone_vol(r,l):
    return (1/3) * (22/7) * (r**2) * ((1**2)-(r**2))**(1/2)

def cube_tsa(s):
    return 6*(s**2)

def cube_vol(s):
    return s**3

def cuboid_tsa(l,b,h):
    return 2*(l*b+b*h+h*1)

def cuboid_vol(l,b,h):
    return l*b*h

def sphere_tsa(r):
    return 4*(22/7)*(r**2)

def sphere_vol(r):
    return (4/3)*(22/7)*(r**3)

def cylinder_tsa(r,h):
    return 2*(22/7)*r*(h+r)

def cylinder_vol(r,h):
    return (22/7)*(r**2)*h

st.title('geometry calculator')

st.header('2D Shapes')

st.subheader('Triangle')

col1,col2=st.columns([1,3])

with col1:
    a=st.number_input('side1:')
    b=st.number_input('side2:')
    c=st.number_input('side3:')

cola,colb=st.columns(2)

with cola:
    st.metric('perimeter',triangle_perimeter(a,b,c))

with colb:
    st.metric('Area',round(triangle_area(a,b,c),2))

############################
st.divider

st.subheader('square')

col1s,col2s=st.columns([1,3])

with col1s:
    s=st.number_input('side: ')

colas,colbs=st.columns(2)

with colas:
    st.metric('perimeter',square_perimeter(s))
    
with colbs:
    st.metric('Area',square_area(s))

##################################rectangle
st.divider

st.subheader('rectangle')

col1r,col2r=st.columns([1,3])

with col1s:
    l=st.number_input('length: ')
    b=st.number_input('breadth: ')

colar,colbr=st.columns(2)

with colar:
    st.metric('perimeter',rectangle_perimeter(l,b))
    
with colbr:
    st.metric('Area',rectangle_area(l,b))

############################circle
st.divider

st.subheader('circle')

col1c,col2c=st.columns([1,3])

with col1s:
   r= st.number_input('Radius: ')

colac,colbc=st.columns(2)

with colac:
    st.metric('perimeter',circle_perimeter(r))
    
with colbc:
    st.metric('Area',circle_area(r),2)

################################################

st.divider()
st.divider()

st.header('3D objects')

st.subheader('Cone')

col1co,col2co=st.columns([1,3])

with col1co:
    r_cone=st.number_input('Radius:',key='r_cone')
    l_cone=st.number_input('lateral side length:',key='l_cone')
colaco,colbco=st.columns(2)

with colaco:
    st.metric('Total Surface Area', cone_tsa(r_cone,l_cone))
    
with colbco:
    st.metric('volume', cone_vol(r_cone,l_cone))

######################################
st.divider()

st.subheader('Cube')

col1co,col2co=st.columns([1,3])

with col1co:
    s_cube=st.number_input('Radius:', key='cube_s')
    
colaco,colbco=st.columns(2)

with colaco:
    st.metric('Total surface area',cube_tsa(s_cube))
    
with colbco:
    st.metric('volume',cube_vol(s_cube))

##################################################
st.divider()

st.subheader('cuboid')

col1_boid,col2_boid=st.columns([1,3])

with col1_boid:
    l=st.number_input('length: ', key="cuboid_l")
    b=st.number_input('breadth: ',key="cuboid_b")
    h=st.number_input('height: ',key="cuboid_h")

cola_boid,colb_boid=st.columns(2)

with cola_boid:
    st.metric('total surface area',cuboid_tsa(l,b,h))
    
with colb_boid:
    st.metric('volume',cuboid_vol(l,b,h))

########################################

st.divider

st.subheader('sphere')

col1_sp,col2_sp=st.columns([1,3])

with col1_sp:
    r_sphere= st.number_input('Radius: ',key='sphere_r')

cola_sp,colb_sp=st.columns(2)

with cola_sp:
    st.metric('total surface area',round((sphere_tsa(r_sphere)),2))
    
with colb_sp:
    st.metric('volume',round(circle_area(r_sphere),2))
              
###################################################cylinder

st.divider

st.subheader('cylinder')

col1co,col2co=st.columns([1,3])

with col1co:
   r_cyl= st.number_input('Radius: ',key='r_cyl')
   h_cyl=st.number_input('Lateral side length:',key='l_cyl')


cola_cyl, colb_cyl=st.columns(2)

with cola_cyl:
    st.metric('total surface area',cylinder_tsa(r_cyl,h_cyl))
    
with colb_cyl:
    st.metric('volume',cylinder_vol(r_cyl, h_cyl))





    
