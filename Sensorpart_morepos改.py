#拆分相机数据，单位转换
def extract_pose(pose_str):
  import re
  global visor_terminal_result
  global visor_QR_ID
  global Recv_cam_table_far
  global Recv_cam_table_near
  global alarm_status
  global current_cam_pose
  global Conversion_method
  global x
  global y
  global z
  global rx
  global ry
  global rz

  visor_QR_ID = ""
  pattern = r'\((.*?)\)'
  match = re.search(pattern,pose_str)

  if match:
    numbers = match.group(1).split(',')
    result_numbers = numbers[1:7]
    if len(numbers)>7:
      result_string = numbers[7:9]
      if result_string[0]=="P":
        visor_QR_ID = result_string[1]
  else:
    textmsg("parse pose failed, data is " + pose_str)
    visor_terminal_result = False
    alarm_status = 1
    return 
   
  if result_numbers[0] == '0' and result_numbers[1] == '0':
    textmsg("pose is 0")
    visor_terminal_result = False
    alarm_status = 2
    return 

  pose = list(map(int, result_numbers))
  pose = [pose[0] / 1000, pose[1] / 1000, pose[2] / 1000, pose[3] / 1000, pose[4] / 1000, pose[5] / 1000]
  # ---- mode1: current_cam_pose == 1 or 2 ----
  if current_cam_pose == 1 and Conversion_method == 1:
    Recv_cam_table_far[3] = r2d(cnc_cam_far_template[3])
    Recv_cam_table_far[4] = r2d(cnc_cam_far_template[4])
    Recv_cam_table_far[5] = r2d(cnc_cam_far_template[5])
    x = abs(Recv_cam_table_far[0]*1000-pose[0])
    y = abs(Recv_cam_table_far[1]*1000-pose[1])
    z = abs(Recv_cam_table_far[2]*1000-pose[2])
    rx = abs(Recv_cam_table_far[3]-pose[3])
    ry = abs(Recv_cam_table_far[4]-pose[4])
    rz = abs(Recv_cam_table_far[5]-pose[5])
    if x>5000 or y>5000 or z>5000 or rx>3000 or ry>3000 or rz>10000:
      textmsg("高处位置偏差过大")
      visor_terminal_result = False
      alarm_status = 3
      return 
  elif current_cam_pose == 2 and Conversion_method == 1:
    Recv_cam_table_near[3] = r2d(cnc_cam_near_template[3])
    Recv_cam_table_near[4] = r2d(cnc_cam_near_template[4])
    Recv_cam_table_near[5] = r2d(cnc_cam_near_template[5])
    x = abs(Recv_cam_table_near[0]*1000-pose[0])
    y = abs(Recv_cam_table_near[1]*1000-pose[1])
    z = abs(Recv_cam_table_near[2]*1000-pose[2])
    rx = abs(Recv_cam_table_near[3]-pose[3])
    ry = abs(Recv_cam_table_near[4]-pose[4])
    rz = abs(Recv_cam_table_near[5]-pose[5])
    if x>2000 or y>2000 or z>2000 or rx>3000 or ry>3000 or rz>3000:
      textmsg("低处位置偏差过大")
      visor_terminal_result = False
      alarm_status = 4
      return 
  elif current_cam_pose == 1 and Conversion_method == 2:
    x = abs(pose[0])
    y = abs(pose[1])
    z = abs(pose[2])
    rx = abs(pose[3])
    ry = abs(pose[4])
    rz = abs(pose[5])
    if x>5000 or y>5000 or z>5000 or rx>3000 or ry>3000 or rz>10000:
      textmsg("高处位置偏差过大")
      visor_terminal_result = False
      alarm_status = 3
      return 
  elif current_cam_pose == 2 and Conversion_method == 2:
    x = abs(pose[0])
    y = abs(pose[1])
    z = abs(pose[2])
    rx = abs(pose[3])
    ry = abs(pose[4])
    rz = abs(pose[5])
    if x>2000 or y>2000 or z>2000 or rx>3000 or ry>3000 or rz>3000:
      textmsg("低处位置偏差过大")
      visor_terminal_result = False
      alarm_status = 4
      return 
  # ---- mode2: current_cam_pose == 3 or 4 ----
  elif current_cam_pose == 3 and Conversion_method == 1:
    Recv_cam_table_far[3] = r2d(cnc_cam_far_template[3])
    Recv_cam_table_far[4] = r2d(cnc_cam_far_template[4])
    Recv_cam_table_far[5] = r2d(cnc_cam_far_template[5])
    x = abs(Recv_cam_table_far[0]*1000-pose[0])
    y = abs(Recv_cam_table_far[1]*1000-pose[1])
    z = abs(Recv_cam_table_far[2]*1000-pose[2])
    rx = abs(Recv_cam_table_far[3]-pose[3])
    ry = abs(Recv_cam_table_far[4]-pose[4])
    rz = abs(Recv_cam_table_far[5]-pose[5])
    if x>5000 or y>5000 or z>5000 or rx>3000 or ry>3000 or rz>10000:
      textmsg("高处位置偏差过大[mode2]")
      visor_terminal_result = False
      alarm_status = 3
      return 
  elif current_cam_pose == 4 and Conversion_method == 1:
    Recv_cam_table_near[3] = r2d(cnc_cam_near_template[3])
    Recv_cam_table_near[4] = r2d(cnc_cam_near_template[4])
    Recv_cam_table_near[5] = r2d(cnc_cam_near_template[5])
    x = abs(Recv_cam_table_near[0]*1000-pose[0])
    y = abs(Recv_cam_table_near[1]*1000-pose[1])
    z = abs(Recv_cam_table_near[2]*1000-pose[2])
    rx = abs(Recv_cam_table_near[3]-pose[3])
    ry = abs(Recv_cam_table_near[4]-pose[4])
    rz = abs(Recv_cam_table_near[5]-pose[5])
    if x>2000 or y>2000 or z>2000 or rx>3000 or ry>3000 or rz>3000:
      textmsg("低处位置偏差过大[mode2]")
      visor_terminal_result = False
      alarm_status = 4
      return 
  elif current_cam_pose == 3 and Conversion_method == 2:
    x = abs(pose[0])
    y = abs(pose[1])
    z = abs(pose[2])
    rx = abs(pose[3])
    ry = abs(pose[4])
    rz = abs(pose[5])
    if x>5000 or y>5000 or z>5000 or rx>3000 or ry>3000 or rz>10000:
      textmsg("高处位置偏差过大[mode2]")
      visor_terminal_result = False
      alarm_status = 3
      return 
  elif current_cam_pose == 4 and Conversion_method == 2:
    x = abs(pose[0])
    y = abs(pose[1])
    z = abs(pose[2])
    rx = abs(pose[3])
    ry = abs(pose[4])
    rz = abs(pose[5])
    if x>2000 or y>2000 or z>2000 or rx>3000 or ry>3000 or rz>3000:
      textmsg("低处位置偏差过大[mode2]")
      visor_terminal_result = False
      alarm_status = 4
      return 
  pose = [pose[0] / 1000, pose[1] / 1000, pose[2] / 1000, d2r(pose[3]), d2r(pose[4]), d2r(pose[5])]
  visor_terminal_result = True
  textmsg("pose is " + str(pose))
  return pose
# 示教偏移坐标转换
def cal_trsf(offset, referer):
  try:
    target = pose_trans(offset, referer)
    return target
  except Exception as e:
    textmsg("Error: "+ str(offset))
    raise e
# 不需要示教偏移坐标转换
def cal_trsf_template(frist_template, new_template, Grasp_pose):

  try:
    Grasp_pose_to_template = pose_trans(pose_inv(frist_template), Grasp_pose)
    new_grasp_pose = pose_trans(new_template,Grasp_pose_to_template)
    return new_grasp_pose
  except Exception as e:
    textmsg("Error: "+ str(new_template))
    raise e
# 获取相机状态
def get_cam_state():
    global visor_terminal_result
    Cam_State = visor_terminal_result
    return Cam_State
# 触发相机，获取相机数据
def action_cam():
  global Send_Cam
  global Recv_Cam
  global Recv_Cam_table
  global cnc_cam_far_template
  global cnc_cam_near_template
  global cnc_cam_far
  global cnc_cam_near
  global alarm_status
  global current_cam_pose
  global Conversion_method
  global cam_mode
  trigger_cam_num = 0
  alarm_status = 0

  # cam_mode == 1: task1(far)/task2(near), current_cam_pose == 1/2
  # cam_mode == 2: task3(far)/task4(near), current_cam_pose == 3/4
  if cam_mode == 1:
    far_job  = "任务1"
    near_job = "任务2"
    far_pose_val  = 1
    near_pose_val = 2
  else:
    far_job  = "任务3"
    near_job = "任务4"
    far_pose_val  = 3
    near_pose_val = 4

  Conversion_method = 1
  sleep(0.1)
  movel(cnc_cam_far, a=1.2, v=2.0)
  visor_changeJob(1, far_job, 0)
  Send_Cam = "TRR100"+visor__poseToVisorStr(get_actual_tcp_pose())
  visor_terminal_result = False
  visor_terminal_result = visor_terminal(1, Send_Cam, 3000)
  Recv_Cam = visor_getResponse(1)
  current_cam_pose = far_pose_val
  Recv_Cam_table=extract_pose(Recv_Cam)
  Cam_State=get_cam_state()
  trigger_cam_num = trigger_cam_num + 1
  log_print("触发拍照坐标发送字符串",Send_Cam,"接受的坐标",Recv_Cam_table,"相机状态",Cam_State,"拍照次数",trigger_cam_num)
  if (Cam_State== False ):
    from math import radians,cos,sin
    radius = 20
    angle = 0
    while (angle<360 and Cam_State== False ):
      var_p = elicopy.deepcopy(pose_add(cnc_cam_far, [radius*cos(radians(angle))/1000,radius*sin(radians(angle))/1000,0,0,0,0]))
      movel(var_p, a=1.2, v=0.25)
      Send_Cam = "TRR100"+visor__poseToVisorStr(get_actual_tcp_pose())
      visor_terminal_result = False
      visor_terminal_result = visor_terminal(1, Send_Cam, 3000)
      Recv_Cam = visor_getResponse(1)
      Recv_Cam_table=extract_pose(Recv_Cam)
      Cam_State=get_cam_state()
      trigger_cam_num = trigger_cam_num + 1
      log_print("触发拍照坐标发送字符串",Send_Cam,"接受的坐标",Recv_Cam_table,"相机状态",Cam_State,"拍照次数",trigger_cam_num)
      angle = angle+90
      if (Cam_State== False ):
        if (angle >= 360):
          alarm_status = 5
          return 
        log_print("高处拍照失败")
      else:
        if Conversion_method == 1:
          cam_law_pose=cal_trsf_template(cnc_cam_far_template,Recv_Cam_table,cnc_cam_near)
        elif Conversion_method == 2:
          cam_law_pose=cal_trsf(Recv_Cam_table,cnc_cam_near)
        else:
          textmsg("坐标转换方法设置错误")
        log_print("高处拍照成功")
  else:
    if Conversion_method == 1:
      cam_law_pose=cal_trsf_template(cnc_cam_far_template,Recv_Cam_table,cnc_cam_near)
    elif Conversion_method == 2:
      cam_law_pose=cal_trsf(Recv_Cam_table,cnc_cam_near)
    else:
      textmsg("坐标转换方法设置错误")
    log_print("高处拍照成功")
  if (Cam_State):
    movel(cam_law_pose, a=1.2, v=0.8)
    sleep(0.5)
    visor_changeJob(1, near_job, 0)
    Send_Cam = "TRR100"+visor__poseToVisorStr(get_actual_tcp_pose())
    visor_terminal_result = False
    visor_terminal_result = visor_terminal(1, Send_Cam, 3000)
    Recv_Cam = visor_getResponse(1)
    current_cam_pose = near_pose_val
    Recv_Cam_table=extract_pose(Recv_Cam)
    Cam_State=get_cam_state()
    trigger_cam_num = trigger_cam_num + 1
    log_print("触发拍照坐标发送字符串",Send_Cam,"接受的坐标",Recv_Cam_table,"相机状态",Cam_State,"拍照次数",trigger_cam_num)
    if (Cam_State== False ):
      log_print("低处拍照失败")
      from math import radians,cos,sin
      radius = 3
      angle = 0
      while (angle<360 and Cam_State== False ):
        var_p = elicopy.deepcopy(pose_add(cam_law_pose, [radius*cos(radians(angle))/1000,radius*sin(radians(angle))/1000,0,0,0,0]))
        movel(var_p, a=1.2, v=0.25)
        Send_Cam = "TRR100"+visor__poseToVisorStr(get_actual_tcp_pose())
        visor_terminal_result = False
        visor_terminal_result = visor_terminal(1, Send_Cam, 3000)
        Recv_Cam = visor_getResponse(1)
        Recv_Cam_table=extract_pose(Recv_Cam)
        Cam_State=get_cam_state()
        trigger_cam_num = trigger_cam_num + 1
        log_print("触发拍照坐标发送字符串",Send_Cam,"接受的坐标",Recv_Cam_table,"相机状态",Cam_State,"拍照次数",trigger_cam_num)
        angle = angle+90
        if (Cam_State== False ):
          if (angle >= 360):
            alarm_status = 6
            return 
          log_print("低处拍照失败")
        else:
          log_print("低处拍照成功")
    else:
      textmsg("低处拍照成功")
    if not(Cam_State== False ):
      return
# 设置任务站点号
def set_cnc_vars():
  global cnc_pick
  global cnc_put
  global cnc_cam_far
  global cnc_cam_near
  global cnc_cam_far_template
  global cnc_cam_near_template
  global Recv_cam_table_far
  global Recv_cam_table_near
  global station_number
  global suffix
  global cam_mode
  if station_number < 10:
      suffix = "_0" + str(station_number)
  else:
      suffix = "_" + str(station_number)
  if cam_mode == 1:
    cnc_cam_far = globals().get("cnc" + suffix + "_cam_far", None)
    cnc_cam_near = globals().get("cnc" + suffix + "_cam_near", None)
    cnc_cam_far_template = globals().get("cnc" + suffix + "_cam_far_template", None)
    cnc_cam_near_template = globals().get("cnc" + suffix + "_cam_near_template", None)
    Recv_cam_table_far = globals().get("Recv" + suffix + "_cam_table_far", None)
    Recv_cam_table_near = globals().get("Recv" + suffix + "_cam_table_near", None)
  else:
    cnc_cam_far = globals().get("cnc" + suffix + "_cam_far_2", None)
    cnc_cam_near = globals().get("cnc" + suffix + "_cam_near_2", None)
    cnc_cam_far_template = globals().get("cnc" + suffix + "_cam_far_template_2", None)
    cnc_cam_near_template = globals().get("cnc" + suffix + "_cam_near_template_2", None)
    Recv_cam_table_far = globals().get("Recv" + suffix + "_cam_table_far_2", None)
    Recv_cam_table_near = globals().get("Recv" + suffix + "_cam_table_near_2", None)
  log_print("CNC坐标赋值",cnc_pick, cnc_put, cnc_cam_far, cnc_cam_near, cnc_cam_far_template, cnc_cam_near_template)
# 计算最终抓取位置
def cnc_pose_transformation(cnc_pick):
  global cnc_cam_far
  global cnc_cam_near_template
  global cnc_pick_new
  global cnc_put_new
  global Recv_Cam_table

  cnc_pick_new = cal_trsf_template(cnc_cam_near_template, Recv_Cam_table, cnc_pick)
  log_print("坐标转换",cnc_pick_new)
  return cnc_pick_new
#记录相机基准位置
def base_pose():
  global Send_Cam
  global Recv_Cam
  global Recv_Cam_table
  global cnc_cam_far_template
  global cnc_cam_near_template
  global cnc_cam_far
  global cnc_cam_near
  global suffix
  global cam_mode

  if cam_mode == 1:
    far_template_key  = "cnc" + suffix + "_cam_far_template"
    near_template_key = "cnc" + suffix + "_cam_near_template"
    far_recv_key      = "Recv" + suffix + "_cam_table_far"
    near_recv_key     = "Recv" + suffix + "_cam_table_near"
    far_job  = "任务1"
    near_job = "任务2"
  else:
    far_template_key  = "cnc" + suffix + "_cam_far_template_2"
    near_template_key = "cnc" + suffix + "_cam_near_template_2"
    far_recv_key      = "Recv" + suffix + "_cam_table_far_2"
    near_recv_key     = "Recv" + suffix + "_cam_table_near_2"
    far_job  = "任务3"
    near_job = "任务4"

  set_cnc_vars()
  sleep(0.1)
  movel(cnc_cam_far, a=1.2, v=2.0)
  visor_changeJob(1, far_job, 0)
  Send_Cam = "TRR100"+visor__poseToVisorStr(get_actual_tcp_pose())
  visor_terminal_result = False
  visor_terminal_result = visor_terminal(1, Send_Cam, 3000)
  Recv_Cam = visor_getResponse(1)
  Recv_Cam_table=extract_pose(Recv_Cam)
  globals()[far_template_key] = Recv_Cam_table
  globals()[far_recv_key] = Recv_Cam_table

  sleep(0.1)
  movel(cnc_cam_near, a=1.2, v=2.0)
  visor_changeJob(1, near_job, 0)
  Send_Cam = "TRR100"+visor__poseToVisorStr(get_actual_tcp_pose())
  visor_terminal_result = False
  visor_terminal_result = visor_terminal(1, Send_Cam, 3000)
  Recv_Cam = visor_getResponse(1)
  Recv_Cam_table=extract_pose(Recv_Cam)
  globals()[near_template_key] = Recv_Cam_table
  globals()[near_recv_key] = Recv_Cam_table

#主程序
def AetherVision_Sentinel():
  global alarm_status
  global visor_terminal_result
  set_cnc_vars()
  action_cam()
  while True:
    if (alarm_status == 1 and visor_terminal_result == False):
      popup("解析位姿失败", "警告", True, False, blocking=True)
      action_cam()
    elif (alarm_status == 2 and visor_terminal_result == False):
      popup("位姿为空", "警告", True, False, blocking=True)
      action_cam()
    elif (alarm_status == 3 and visor_terminal_result == False):
      popup("高处位置偏差过大", "警告", True, False, blocking=True)
      action_cam()
    elif (alarm_status == 4 and visor_terminal_result == False):
      popup("低处位置偏差过大", "警告", True, False, blocking=True)
      action_cam()
    elif (alarm_status == 5 and visor_terminal_result == False):
      popup("高处拍照失败", "警告", True, False, blocking=True)
      action_cam()
    elif (alarm_status == 6 and visor_terminal_result == False):
      popup("低处拍照失败", "警告", True, False, blocking=True)
      action_cam()
    else:
      break
#需在示教器全局变量定义
def global_var_define():
  global station_number # 任务站点号
  global cam_mode # 相机任务模式,1=任务1+2, 2=任务3+4
  global cnc_cam_far # 相机远点坐标
  global cnc_cam_near # 相机近点坐标
  global cnc_cam_far_template # 相机远点模板坐标
  global cnc_cam_near_template # 相机近点模板坐标
  global Send_Cam # 发送的位姿字符串
  global Recv_Cam # 接受的位姿字符串
  global Recv_Cam_table # 接受的位姿列表
  global cnc_01_cam_far # 站点1相机远点坐标
  global cnc_01_cam_near # 站点1相机近点坐标
  global cnc_01_cam_far_template # 站点1相机远点模板坐标
  global cnc_01_cam_near_template # 站点1相机近点模板坐标
  global cnc_01_cam_far_2 # 站点1相机远点坐标[mode2]
  global cnc_01_cam_near_2 # 站点1相机近点坐标[mode2]
  global cnc_01_cam_far_template_2 # 站点1相机远点模板坐标[mode2]
  global cnc_01_cam_near_template_2 # 站点1相机近点模板坐标[mode2]
  global cnc_pick_new # 最终抓取位置
  global cnc_put_new # 最终放置位置
  global Recv_01_cam_table_far #用于判断远点位姿是否偏差过大
  global Recv_01_cam_table_near #用于判断近点位姿是否偏差过大
  global Recv_01_cam_table_far_2 #用于判断远点位姿是否偏差过大[mode2]
  global Recv_01_cam_table_near_2 #用于判断近点位姿是否偏差过大[mode2]
  global alarm_status # 报警状态
  global current_cam_pose # 当前相机拍照位置,1/3为远点，2/4为近点
  global Conversion_method # 坐标转换方法,1为不示教偏移，2为示教偏移
  global visor_terminal_result #相机状态
  global cnc_01_pick # 站点1抓取坐标
  global cnc_01_put # 站点1放置坐标
  global cnc_pick # 原始抓取坐标
  global cnc_put # 原始放置坐标
  global Recv_cam_table_far #用于判断远点位姿是否偏差过大
  global Recv_cam_table_near #用于判断近点位姿是否偏差过大
  global suffix # 站点后缀
  global x # 位姿x与基准坐标的差值
  global y # 位姿y与基准坐标的差值
  global z # 位姿z与基准坐标的差值
  global rx # 位姿rx与基准坐标的差值
  global ry # 位姿ry与基准坐标的差值
  global rz # 位姿rz与基准坐标的差值