import os, sys
import open3d as o3d
import numpy as np

KEY_LEFT  = 263
KEY_RIGHT = 262
KEY_UP    = 265
KEY_DOWN  = 264

angle_step = np.pi / 180
translation_step = 0.005
scale_up = 1.1
scale_down = 0.9

front = None
back = None

def key_callback_updown_angle_step(vis, action, mods):

    global angle_step, translation_step

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:

        if ctrl_pressed:
            
            angle_step *= 1.5

        else:

            angle_step *= 1.1
    else:

        if ctrl_pressed:
            
            angle_step *= 0.5

        else:

            angle_step *= 0.9

    return True

def key_callback_updown_translation_step(vis, action, mods):

    global angle_step, translation_step

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:

        if ctrl_pressed:
            
            translation_step *= 1.5

        else:

            translation_step *= 1.1
    else:

        if ctrl_pressed:
            
            translation_step *= 0.5

        else:

            translation_step *= 0.9

    return True

def key_callback_1(vis, action, mods):

    if front is None or back is None:
        return False

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:
        angle = -angle_step
    else:
        angle = angle_step

    if ctrl_pressed:
        angle *= 10

    rotation = np.array([[np.cos(angle), 0, np.sin(angle), 0],
        [0, 1, 0, 0],
        [-np.sin(angle), 0, np.cos(angle), 0],
        [0, 0, 0, 1]])

    transform = rotation #@ transform
    front.transform(transform)
    back.transform(transform)

    return True

def key_callback_2(vis, action, mods):

    if front is None or back is None:
        return False

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:
        angle = -angle_step
    else:
        angle = angle_step

    if ctrl_pressed:
        angle *= 10

    rotation = np.array([[1, 0, 0, 0],
        [0, np.cos(angle), -np.sin(angle), 0],
        [0, np.sin(angle), np.cos(angle), 0],
        [0, 0, 0, 1]])

    transform = rotation #@ transform
    front.transform(transform)
    back.transform(transform)

    return True

def key_callback_3(vis, action, mods):

    if front is None or back is None:
        return False

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:
        angle = -angle_step
    else:
        angle = angle_step

    if ctrl_pressed:
        angle *= 10

    rotation = np.array([[np.cos(angle), -np.sin(angle), 0, 0],
        [np.sin(angle), np.cos(angle), 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]])

    transform = rotation #@ transform
    front.transform(transform)
    back.transform(transform)

    return True

def key_callback_4(vis, action, mods):

    if front is None or back is None:
        return False

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:
        offset = -translation_step
    else:
        offset = translation_step

    if ctrl_pressed:
        offset *= 10

    translate = np.array([[1, 0, 0, offset],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]])

    transform = translate
    front.transform(transform)
    back.transform(transform)

    return True

def key_callback_5(vis, action, mods):

    if front is None or back is None:
        return False

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:
        offset = -translation_step
    else:
        offset = translation_step

    if ctrl_pressed:
        offset *= 10

    translate = np.array([[1, 0, 0, 0],
        [0, 1, 0, offset],
        [0, 0, 1, 0],
        [0, 0, 0, 1]])

    transform = translate
    front.transform(transform)
    back.transform(transform)

    return True

def key_callback_6(vis, action, mods):

    if front is None or back is None:
        return False

    shift_pressed = (mods & 0x1) != 0
    ctrl_pressed = (mods & 0x2) != 0

    #if action == 1: # on pressing

    if shift_pressed:
        offset = -translation_step
    else:
        offset = translation_step

    if ctrl_pressed:
        offset *= 10

    translate = np.array([[1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, offset],
        [0, 0, 0, 1]])

    transform = translate
    front.transform(transform)
    back.transform(transform)

    return True

def key_callback_reset_step(vis, action, mod):

    global angle_step, translation_step, scale

    angle_step = np.pi / 180
    translation_step = 0.005
    scale_up = 1.3
    scale_down = 0.7

    return True
    
def key_callback_scale_up(vis, action, mod):

    if front is None or back is None:
        return False

    if action == 1: # on pressing
    
        scale = np.array([
            [scale_up, 0,        0,        0],
            [0,        scale_up, 0,        0],
            [0,        0,        scale_up, 0],
            [0,        0,        0,        1]])

        transform = scale
        front.transform(transform)
        back.transform(transform)
   
    return True


def key_callback_scale_down(vis, action, mod):

    if front is None or back is None:
        return False

    if action == 1: # on pressing

        scale = np.array([
            [scale_down, 0,          0,          0],
            [0,          scale_down, 0,          0],
            [0,          0,          scale_down, 0],
            [0,          0,          0,          1]])

        transform = scale
        front.transform(transform)
        back.transform(transform)
    
    return True

def key_callback_toggle(vis, action, mod):

    if front is None or back is None:
        return False

    if action == 1: # on pressing

        front_colors = np.asarray(front.vertex_colors, copy=True)
        back_colors = np.asarray(back.vertex_colors, copy=True)

        front.vertex_colors = o3d.utility.Vector3dVector(back_colors)
        back.vertex_colors = o3d.utility.Vector3dVector(front_colors)

    return True

def main():

    global front, back

    argv = sys.argv
    argc = len(argv)
    
    print('%s creates mesh from point cloud' % argv[0])
    print('[usage] python %s <point cloud PLY>' % argv[0])
    
    if argc < 2:
        quit()
    
    pcd = o3d.io.read_point_cloud(argv[1])
    
    reverse = False
    if argc > 2 and argv[2] == '-reverse':
        reverse = True
    
    # 法線の推定
    pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
    pcd.orient_normals_consistent_tangent_plane(10)
    
    # ポアソン表面再構成によるメッシュ作成
    front, densities = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pcd, depth=9)
    
    # 不要な低密度部分を削除（オプション）
    vertices_to_remove = densities < np.quantile(densities, 0.01)
    front.remove_vertices_by_mask(vertices_to_remove)

    center = front.get_center()
    front.translate(-center)
    
    vertices = np.asarray(front.vertices)
    triangles = np.asarray(front.triangles)
    colors = np.asarray(front.vertex_colors)

    back = o3d.geometry.TriangleMesh()
    back.vertices = o3d.utility.Vector3dVector(vertices)
    back.triangles = o3d.utility.Vector3iVector(triangles[:,[0,2,1]])
    back.vertex_colors = o3d.utility.Vector3dVector(colors * 0.5)
   
    # 結果の表示

    print('Hit T-key to toggle front and back')

    # 可視化の設定
    vis = o3d.visualization.VisualizerWithKeyCallback()
    vis.create_window()
    vis.add_geometry(front)
    vis.add_geometry(back)
    vis.register_key_action_callback(ord("0"), key_callback_reset_step)
    vis.register_key_action_callback(ord("1"), key_callback_1)
    vis.register_key_action_callback(ord("2"), key_callback_2)
    vis.register_key_action_callback(ord("3"), key_callback_3)
    vis.register_key_action_callback(ord("4"), key_callback_4)
    vis.register_key_action_callback(ord("5"), key_callback_5)
    vis.register_key_action_callback(ord("6"), key_callback_6)
    vis.register_key_action_callback(ord("7"), key_callback_updown_angle_step)
    vis.register_key_action_callback(ord("8"), key_callback_updown_translation_step)
    vis.register_key_action_callback(ord("T"), key_callback_toggle)
    vis.register_key_action_callback(KEY_UP, key_callback_scale_up)
    vis.register_key_action_callback(KEY_DOWN, key_callback_scale_down)

    # 実行
    vis.run()
    vis.destroy_window()

    # 結果の保存
    base = os.path.basename(argv[1])
    filename = os.path.splitext(base)[0]
    dst_path = '%s_mesh.ply' % filename

    o3d.io.write_triangle_mesh(dst_path, front+back)
    print('save %s' % dst_path)

if __name__ == '__main__':
    main()
