# Ảnh sinh bằng AI

## Model / công cụ

- Công cụ sinh ảnh: **OpenAI image_gen tích hợp trong Codex**, dùng skill imagegen và chế độ sinh ảnh mới. Công cụ không trả tên model/phiên bản cụ thể; không tự suy đoán tên model, seed hay sampler. Không dùng Stable Diffusion, Colab hoặc CLI/API bên ngoài.
- Mỗi ảnh là một lượt sinh độc lập; không cắt nhiều ảnh từ một collage, không lật/crop một ảnh để tăng số lượng. Giữ nguyên PNG đầu ra trong `ai_images/`. Kích thước thực tế: 1672×941 px.
- Bối cảnh hướng tới Việt Nam và góc nhìn dashcam. Chi tiết địa danh, biển số, biển hiệu trong ảnh là nội dung tổng hợp, không phải bằng chứng một địa điểm/sự kiện thật.

## Số ảnh sinh ra và giữ lại

| Mục | Số lượng |
|---|---:|
| Ảnh đã sinh thành công | 25 |
| Ảnh giữ lại | 25 |
| Ảnh loại | 0 |
| Nhóm kịch bản | 5 |
| Box person | 56 |
| Box car | 45 |
| Box bus | 20 |
| Tổng box | 121 |
| Box có occluded=1 | 55 |
| Box có truncated=true | 12 |

Không gặp ảnh hỏng nặng cần loại trong các lượt sinh này. Có sai lệch nhỏ giữa prompt và ảnh (mức che, số người/xe hoặc chi tiết chữ); các trường hợp vẫn đúng nhóm và đủ rõ để gán nhãn được giữ và ghi cụ thể ở bảng QC bên dưới. Không tạo số ảnh loại giả để mô tả quá trình thử nghiệm.

| Nhóm | Kịch bản | Số ảnh | File |
|---|---|---:|---|
| G1 | Trẻ em xuất hiện từ sau xe buýt đang đỗ | 5 | `g1_01.png` – `g1_05.png` |
| G2 | Đêm mưa, người băng qua đường | 5 | `g2_01.png` – `g2_05.png` |
| G3 | Ngõ hẹp ban ngày, nhiều người và xe đỗ | 5 | `g3_01.png` – `g3_05.png` |
| G4 | Sương mù hoặc ngược sáng | 5 | `g4_01.png` – `g4_05.png` |
| G5 | Giờ tan tầm đông đúc | 5 | `g5_01.png` – `g5_05.png` |

## Prompt và quá trình điều chỉnh

Sinh thử 5 ảnh đầu tiên (`g1_01` đến `g5_01`), quan sát ảnh rồi sửa prompt cho 20 ảnh tiếp theo. Các prompt yêu cầu tiếp xúc bánh–đường, phối cảnh và cơ thể hợp lý để tránh lặp các lỗi của lô CARLA, nhưng các yêu cầu đó vẫn cần kiểm tra trên đầu ra.

- **G1:** ảnh đầu có bus rất sát camera và bị cắt biên; các biến thể tiếp theo yêu cầu xe xa hơn, đổi bên đỗ, màu áo và mức người lộ ra. Ảnh thực tế có thể lộ nhiều hơn prompt; nhãn theo phần thật sự nhìn thấy.
- **G2:** giữ mưa nhìn thấy và phản chiếu, đổi áo mưa/ô, cự ly và số người; thêm người bị bus che. Sau lượt đầu bổ sung yêu cầu kính xe tối/phản chiếu, hạn chế người trong cabin để giảm trường hợp khó xác định.
- **G3:** đổi kiểu xe đỗ, chiều rộng ngõ, số người; bổ sung người đi xe đạp để kiểm tra quy tắc gán person mà không gán xe đạp.
- **G4:** kết hợp sương mù và ngược sáng, thay cự ly bus/car/person; thêm người bị car hoặc cây che. Không coi vật tương phản thấp là vật bị che nếu hình học vẫn lộ đầy đủ.
- **G5:** tăng lớp giao thông và tương tác, thay ánh sáng/thời tiết; thêm người lái xe máy ở một số ảnh. Mỗi người/xe được rà riêng theo ảnh thực tế, không lấy số lượng mô tả trong prompt làm số nhãn.

Toàn bộ prompt chính xác và quyết định giữ từng ảnh nằm trong [ai_generation.json](ai_generation.json). Bên dưới lặp lại prompt đầy đủ để có thể đọc và tái sử dụng; công cụ không cung cấp seed nên không bảo đảm tái tạo đúng pixel.

<details>
<summary>g1_01.png · prompt v1</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic road-scene training image, G1 sample 01. Generate ONE landscape 16:9 dashcam photograph from inside a stationary car, camera approximately 1.6 m high, looking forward on a Vietnamese residential street in overcast daylight. A parked mid-size city bus at the curb partially blocks the view of a school-age child who is stepping into view from behind the front edge of the bus. The child's head, torso and one leg are clearly visible, the other portion plausibly occluded by the bus; no collision, no injury, traffic is stopped. One ordinary passenger car is parked farther along the opposite curb. Vietnamese narrow townhouses, overhead utility cables, concrete sidewalks and modest street vegetation. Natural documentary camera exposure and realistic imperfect asphalt; all vehicle tires correctly contact the road, coherent perspective and shadows, physically separate people and vehicles. Important: genuinely forward-facing road-level dashcam viewpoint, entire road scene, no exterior camera looking back at a car, no collage, no labels or bounding boxes, no watermark, no cinematic shallow depth of field, no extra children, no deformed anatomy, no floating vehicles.
```

</details>

<details>
<summary>g1_02.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese residential street near a small school in cool early morning. A yellow mid-size bus is parked on the LEFT curb about 12 metres ahead; a school-age girl with a red backpack is emerging from behind its front edge. About half her body is visible and half plausibly occluded by the bus, both visible body and bus edge crisp. One blue hatchback is parked on the right. Keep the bus mostly within frame; show room around its tires. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g1_03.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese village street in bright overcast daylight after rain. A white bus with a green stripe is parked on the RIGHT curb 10 metres away; a child in an orange rain jacket with a small backpack has stepped into view around its rear edge, about three quarters of the child's body visible. One silver car is parked farther along the left. Wet patches but no heavy rain; clear natural occlusion, not bodies merging with metal. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g1_04.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A quiet Vietnamese suburban road in warm late-afternoon light. A blue minibus is parked on the LEFT, 8–10 metres ahead; a child in a pale blue school uniform is just peeking from behind its front edge, only head, shoulders and one arm visible, the rest genuinely occluded. The visible head and shoulders occupy a substantial part of the image, not a tiny distant dot. One white car waits farther ahead on the right. Realistic separation between the child and bus. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g1_05.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A broad Vietnamese residential lane under cloudy daylight. A cream-colored parked school bus is on the RIGHT, about 14 metres ahead; a school-age child in a green shirt has just fully emerged from behind the front edge and is taking a cautious step into view, full body visible. One red compact car farther along the opposite curb. Bus and child not oversized; preserve clear forward road perspective. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g2_01.png · prompt v1</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic road-scene training image. Generate ONE landscape 16:9 photorealistic forward-facing dashcam photograph, camera 1.6 m high inside a stationary car; only a narrow dashboard edge at the bottom. Group G2, sample 01: Hanoi urban road at night in heavy visible rain. One adult wearing a yellow rain jacket walks across a zebra crossing in front of the camera, full body discernible against a dark wet road. A city bus waits to one side and one sedan waits farther behind the pedestrian. Visible rain streaks in headlights, wet asphalt reflections, modest Vietnamese shops, utility wires. Rain and low light are real challenges, but the person's head, arms and feet remain distinguishable. Natural documentary capture, plausible Vietnamese architecture and street materials, coherent road geometry, all tires in contact with road, realistic separate human bodies and vehicle shapes. No collision, injury, collage, annotations, bounding boxes, watermark or cinematic shallow depth of field. Background objects can be small but nearby subjects must be clear enough to label.
```

</details>

<details>
<summary>g2_02.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. Hanoi at night in visible heavy rain. A single adult with a blue umbrella and dark coat walks across a zebra crossing, body below the umbrella and feet clearly visible. A parked city bus waits on the RIGHT and one silver sedan waits on the left behind the crossing. Strong wet-road reflections and rain streaks in headlights, Vietnamese storefronts, documentary contrast without hiding all limb boundaries. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g2_03.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese city street at night in heavy rain. Two adults in distinct orange and purple raincoats walk across the road at different distances; both visible head to feet and spatially separated. A mid-size bus is farther ahead and one dark car waits near the LEFT curb behind them. Rain streaks, shallow puddles and reflected shop lights, no umbrella, keep human contours discernible. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g2_04.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A narrow Vietnamese urban road at night in heavy rain. A city bus parked along the RIGHT curb partially occludes one adult in a blue rain jacket who is stepping around its front edge; about half the person is visible. One compact white car is farther ahead on the opposite side. Real rain streaks in illumination, realistic water reflections, no overloaded neon, visible remaining limbs. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g2_05.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese three-lane road at night in steady heavy rain. One adult in a light grey raincoat crosses near the centre at a moderate distance, full body visible. A bus is waiting farther along the LEFT lane and one dark red car is behind the crossing on the right. Rain visibly falling, red tail-light and white headlight reflections, local shops and trees; keep the road perspective natural. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g3_01.png · prompt v1</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic road-scene training image. Generate ONE landscape 16:9 photorealistic forward-facing dashcam photograph, camera 1.6 m high inside a stationary car; only a narrow dashboard edge at the bottom. Group G3, sample 01: a narrow Vietnamese residential alley in clear daytime. Two pedestrians in different everyday clothes walk near the sides of the lane; one is partly occluded by a parked compact car. One parked van is farther along the opposite curb. Closely spaced townhouses, gates, potted plants and overhead utility wires. Four main labelable instances: two people and two parked road vehicles. Enough alley remains to see the forward-driving viewpoint; use believable pedestrian scale. Natural documentary capture, plausible Vietnamese architecture and street materials, coherent road geometry, all tires in contact with road, realistic separate human bodies and vehicle shapes. No collision, injury, collage, annotations, bounding boxes, watermark or cinematic shallow depth of field. Background objects can be small but nearby subjects must be clear enough to label.
```

</details>

<details>
<summary>g3_02.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A narrow Saigon residential alley in clear midday. A small hatchback is parked on the LEFT and a delivery van is parked farther along the RIGHT, leaving a narrow passage. Two adults in different clothes walk along the alley, one partially occluded by the van and the other fully visible nearer the camera. Concrete house gates, balcony plants, overhead utility wires; dry road, no bus. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g3_03.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A narrow northern Vietnamese alley in soft morning sunlight. One parked SUV on the RIGHT and a small compact car on the LEFT. Two fully visible pedestrians and one adult riding a bicycle slowly toward the camera, all separate with different clothing; the cyclist and bicycle are physically coherent. Potted plants and close townhouses, clear daytime forward dashcam view. No bus and no extra traffic. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g3_04.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A tight Vietnamese residential alley in overcast daytime. Two parked cars on opposite sides and one small van farther down the lane. Three adult pedestrians at different distances: one mostly visible, one partly occluded by a parked car, and one on the opposite side. Clearly distinguish each visible person and each parked vehicle. Closely spaced gates and worn pavement; no bus. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g3_05.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A narrow Vietnamese neighborhood lane in bright daytime with laundry balconies and small shopfronts. Two parked compact cars constrict the road. Three pedestrians: a parent with a school-age child walking together along the left edge and a separate adult near the right car, with a small portion of that adult occluded. Keep faces and limbs plausible and bodies distinct. No bus; depth and scale consistent with a dashcam. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g4_01.png · prompt v1</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic road-scene training image. Generate ONE landscape 16:9 photorealistic forward-facing dashcam photograph, camera 1.6 m high inside a stationary car; only a narrow dashboard edge at the bottom. Group G4, sample 01: a Vietnamese two-lane road in dense morning fog. One mid-size bus and one passenger car are ahead, while a single adult in a blue jacket walks on the roadside. Dense fog softens the background and lowers contrast, but the bus and car outlines and the person's head and feet remain discernible. Vietnamese low-rise homes, roadside vegetation, concrete utility poles. Depth-dependent realistic fog, not a flat white overlay. Natural documentary capture, plausible Vietnamese architecture and street materials, coherent road geometry, all tires in contact with road, realistic separate human bodies and vehicle shapes. No collision, injury, collage, annotations, bounding boxes, watermark or cinematic shallow depth of field. Background objects can be small but nearby subjects must be clear enough to label.
```

</details>

<details>
<summary>g4_02.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A hilly Vietnamese two-lane road in dense morning fog. One bus is approaching in the LEFT lane, one small passenger car travels ahead near the middle, and an adult in a red jacket walks on the RIGHT roadside. Fog thickens naturally with depth while nearby tires and the person's full body remain distinguishable. Modest hillside homes, utility poles and banana plants, no heavy rain. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g4_03.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A flat rural Vietnamese road in strong low sunset BACKLIGHT. One bus ahead on the RIGHT and one parked blue passenger car on the LEFT; a single pedestrian with a light shirt walks near the right road edge. Low sun near the vanishing point, natural glare and long shadows make the pedestrian lower contrast but still labelable head to feet. Visible foreground road surface and vehicle boundaries, not a fully white frame. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g4_04.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese town road in denser morning fog, forward dashcam. A large bus travels ahead at moderate distance; a passenger car is parked nearer the LEFT curb and partially occludes one adult in a yellow jacket stepping into view at its front edge. Soft background silhouettes and depth-dependent fog; visible portion of the person clearly distinct from the car. Keep bus and car separately identifiable. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g4_05.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese low-rise town street in strong early-morning BACKLIGHT with light haze. A bus ahead near the centre, one car parked on the LEFT, two pedestrians at the RIGHT roadside, one closer and one partly occluded by a roadside tree. Warm sun flare controlled so foreground road, visible limbs and vehicle outlines remain discernible. Plausible scale, no artificial white fog overlay. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g5_01.png · prompt v1</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic road-scene training image. Generate ONE landscape 16:9 photorealistic forward-facing dashcam photograph, camera 1.6 m high inside a stationary car; only a narrow dashboard edge at the bottom. Group G5, sample 01: a busy Vietnamese city street during evening rush hour. A dense but stationary traffic queue of four distinct passenger cars and one city bus ahead, with three pedestrians in differing clothes near a marked crossing and sidewalk. One pedestrian is partly occluded by a car. Layered urban storefronts and utility wires, warm evening light. This is a crowded believable road scene, with foreground people and vehicles visibly separated rather than fused together. Avoid motorcycles in this particular frame so the person/car/bus classes are clearly inspectable. Natural documentary capture, plausible Vietnamese architecture and street materials, coherent road geometry, all tires in contact with road, realistic separate human bodies and vehicle shapes. No collision, injury, collage, annotations, bounding boxes, watermark or cinematic shallow depth of field. Background objects can be small but nearby subjects must be clear enough to label.
```

</details>

<details>
<summary>g5_02.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A busy Vietnamese city boulevard at evening rush hour. Dense stationary traffic: a city bus ahead in the LEFT lane, four distinct passenger cars in a queue, two motorcycle riders with helmets, and three pedestrians near a marked crossing. Riders and motorcycles anatomically coherent and separate, no motorcycle passengers. One pedestrian partly occluded by a car. Warm dusk light, local storefronts and utility wires, layered traffic depth. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g5_03.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A crowded Saigon intersection in morning rush hour. One city bus on the RIGHT, three passenger cars, four pedestrians crossing at different positions, and two helmeted motorcycle riders waiting in traffic. Distinct vehicle silhouettes, natural partial occlusions, physically separate people. Busy Vietnamese streetscape and realistic lane geometry; no accident or aggression, forward-facing dashcam. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g5_04.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A busy Vietnamese street at dusk in the evening commute. A bus ahead, three passenger cars queued close together and four pedestrians near the crosswalk and sidewalk, with one person partly hidden behind a car. No motorcycles in this frame. Brake lights and street lamps, believable traffic density and deep street perspective; keep people distinct and visible enough to label. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

<details>
<summary>g5_05.png · prompt v2</summary>

```text
Use case: photorealistic-natural. Asset type: one synthetic training image for Vietnamese road object detection. Generate ONE landscape 16:9 photorealistic forward-facing DASHCAM photograph, camera about 1.6 m high inside a stopped car, only a narrow dashboard edge at bottom. A Vietnamese city road in rainy late-afternoon rush hour, still daylight. Four passenger cars and a bus fill the lanes ahead, three pedestrians navigate a crossing, and two helmeted motorcycle riders wait beside the queue with no passengers. Wet asphalt and subdued daylight reflections. One person partially occluded, others mostly visible; grounded vehicles and coherent bodies. Constraints: natural documentary exposure, coherent human anatomy, physically separate people/vehicles, believable Vietnamese narrow buildings and street materials, tire contact and shadows correct. Bus windows and car windows dark/reflective so no occupants are discernible inside. No collision or injury. No collage, labels, bounding boxes, watermark, timestamp or cinematic shallow depth of field. Do not fill the distant background with extra recognizable people; main instances must remain clearly labelable. One independent photograph, not a contact sheet.
```

</details>

## Gán nhãn và kiểm tra

- File nhãn: [ai_images/boxes.xml](../ai_images/boxes.xml), CVAT for images 1.1, task `Day17-ai-images`, đúng danh sách PNG và kích thước gốc.
- Ba lớp: `person`; `car` gồm ô tô con/xe tải/van; `bus` gồm xe buýt/xe khách. Người đang lái xe hai bánh được gán person; không gán xe máy, xe đạp, ô, bóng, phản chiếu hoặc người trên biển quảng cáo. Người thật nhìn rõ qua kính xe được rà riêng và gán phần nhìn thấy; không dựng người từ bóng mờ không xác định.
- Box ôm phần nhìn thấy, mỗi vật một box; không suy diễn vùng cơ thể/xe bị che. Vật quá nhỏ dưới khoảng 20×20 px được bỏ qua; các vật nhỏ ở nền không được phóng thành box lớn. `occluded=1` khi bị vật khác che; cắt biên ảnh dùng `truncated=true`. Mưa, sương hoặc ngược sáng tự nó không phải occlusion.
- Nhãn được **trợ lý Codex tạo theo quan sát ảnh**, dựng box ở bản xem 960×540 rồi đổi tọa độ về kích thước PNG gốc. Sau đó vẽ overlay để rà lần hai, điều chỉnh box thiếu/sai biên và đối chiếu XML bằng parser có sẵn. Thuộc tính `source=auto` giữ đúng nguồn nhãn do trợ lý tạo; không tuyên bố đã có người học hoặc mentor ký duyệt, không báo IoU/độ chính xác khi chưa có ground truth độc lập.
- Danh sách ảnh được chốt trước lần xuất XML cuối. [ai_manifest.json](ai_manifest.json) ghi SHA-256, kích thước và số box từng ảnh để phát hiện ảnh bị thay sau khi gán nhãn.
- Kiểm tra cấu trúc bằng `python scripts/check_day17.py`; kiểm tra khả năng mở lại bằng `python scripts/label_ai.py --resume ai_images/boxes.xml`. Kết quả kiểm tra cấu trúc không thay thế việc quan sát ảnh.

### Ảnh vẽ box để đối chiếu

Màu đỏ: person; xanh: car; vàng: bus. Chữ `occ` là bị che, `cut` là cắt biên. PNG huấn luyện gốc không bị vẽ nhãn lên.

**G1 · Trẻ em xuất hiện từ sau xe buýt đang đỗ**

![Box G1](ai_qc/g1.jpg)

**G2 · Đêm mưa, người băng qua đường**

![Box G2](ai_qc/g2.jpg)

**G3 · Ngõ hẹp ban ngày, nhiều người và xe đỗ**

![Box G3](ai_qc/g3.jpg)

**G4 · Sương mù hoặc ngược sáng**

![Box G4](ai_qc/g4.jpg)

**G5 · Giờ tan tầm đông đúc**

![Box G5](ai_qc/g5.jpg)

### Quyết định QC theo từng ảnh

| Ảnh | Box | Quyết định và quan sát |
|---|---:|---|
| [g1_01.png](../ai_images/g1_01.png) | 3 | Giữ: góc dashcam và trẻ ló từ sau xe buýt đúng G1; bus sát camera bị cắt biên trên/phải, đã ghi truncated. Người bị bus che một phần. Cần gán phần nhìn thấy, không suy diễn chân/tay khuất. |
| [g1_02.png](../ai_images/g1_02.png) | 3 | Giữ: trẻ mang ba lô đỏ xuất hiện ở mép xe buýt đỗ trước khu trường học, bị che một phần thân. Bus hầu hết trong khung, khác cự ly và bên đỗ so với G1_01; gán car cho hatchback xanh bên phải. |
| [g1_03.png](../ai_images/g1_03.png) | 3 | Giữ: trẻ ở mép sau xe buýt đỗ, đường khu dân cư sau mưa đúng nhóm G1. Trẻ lộ gần toàn thân hơn mức 3/4 yêu cầu trong prompt; gán theo ảnh thực tế, không bật occluded chỉ theo prompt. Bàn chân chạm biên phải nên ghi truncated. |
| [g1_04.png](../ai_images/g1_04.png) | 3 | Giữ: trẻ chỉ lộ đầu, một phần thân và cánh tay ở mép bus, bổ sung mức che lớn. Phần lộ nhiều hơn chỉ đầu/vai trong prompt; box bao theo ảnh thực, không bao các chân bị xe che. |
| [g1_05.png](../ai_images/g1_05.png) | 3 | Giữ: xe buýt ở xa hơn, trẻ đã lộ toàn thân cạnh mép đầu xe, bổ sung mức không che so với G1_01. Tiếp đất và phối cảnh nhìn chung hợp lý; không suy ra quỹ đạo chuyển động chỉ từ ảnh tĩnh. |
| [g2_01.png](../ai_images/g2_01.png) | 4 | Giữ: đêm mưa có vệt mưa và phản chiếu rõ, người áo vàng băng qua đường. Có thêm người lái xe nhìn rõ qua kính bus nên bổ sung box person cho phần nhìn thấy; xe máy đỗ bên phải không gán theo taxonomy. Chữ/biển số là chi tiết AI, không dùng để đánh giá OCR. |
| [g2_02.png](../ai_images/g2_02.png) | 3 | Giữ: đêm mưa, người cầm ô băng qua vạch và hai xe nhìn rõ. Ô che đầu nên box person chỉ bao phần thân/chân nhìn thấy, không bao cả tán ô; bus bị cắt mép phải. |
| [g2_03.png](../ai_images/g2_03.png) | 4 | Giữ: hai người áo mưa khác màu và cự ly khác nhau, bus/car còn phân biệt rõ trong mưa. Giữ toàn bộ người kể cả người nhỏ hơn ở phía phải; phản sáng không đưa vào box vật thể. |
| [g2_04.png](../ai_images/g2_04.png) | 3 | Giữ: người áo xanh chỉ lộ một phần ở mép bus trong đêm mưa, bổ sung ca che thực sự. Bus sát camera bị cắt khung; xe con xa vẫn đủ lớn để gán nhãn. |
| [g2_05.png](../ai_images/g2_05.png) | 3 | Giữ: người áo sáng ở giữa đường mưa tối, bus và sedan tách biệt, tỷ lệ người nhỏ hơn các ảnh G2 khác. Không bật occluded vì áo/người nhạt màu dưới mưa. |
| [g3_01.png](../ai_images/g3_01.png) | 4 | Giữ: ngõ hẹp ban ngày, hai người và hai xe đỗ, một người bị xe gần che một phần. Xe sát mép trái bị cắt khung và phần dưới bị dashboard che, đã ghi thuộc tính tương ứng. |
| [g3_02.png](../ai_images/g3_02.png) | 4 | Giữ: ngõ hẹp ban ngày, hatchback và van đỗ hai phía, hai người khác cự ly; người áo đỏ ở mép van bị che một phần. Không coi xe van là bus; gán car theo GUIDE. |
| [g3_03.png](../ai_images/g3_03.png) | 5 | Giữ: hai người đi bộ và một người đi xe đạp, hai xe đỗ làm hẹp ngõ. Gán person cho người lái xe đạp, không gán box xe đạp. SUV bị cắt mép phải; rà phần thân/chân người phía sau giỏ xe. |
| [g3_04.png](../ai_images/g3_04.png) | 6 | Giữ: ba xe đỗ, ba người trong ngõ hẹp; người sau ô tô đen chỉ lộ đầu và phần vai/tay. Box người này chỉ bao phần lộ, không kéo xuống chân bị xe che. |
| [g3_05.png](../ai_images/g3_05.png) | 5 | Giữ: người lớn và trẻ đi cùng nhau, người thứ ba bị ô tô trắng che một phần; hai xe đỗ đúng nhóm ngõ hẹp ban ngày. Tách từng người, không gộp nhóm người đi cạnh nhau. |
| [g4_01.png](../ai_images/g4_01.png) | 3 | Giữ: sương mù có suy giảm tương phản theo khoảng cách, bus/car/person còn phân biệt được. Không bật occluded chỉ vì sương làm vật nhạt màu. |
| [g4_02.png](../ai_images/g4_02.png) | 3 | Giữ: đường đồi có sương, bus đi đối diện, car phía trước và người lề phải; các lớp còn phân biệt được. Đèn xe sáng trong sương không đưa vào box, không bật occluded chỉ do tương phản thấp. |
| [g4_03.png](../ai_images/g4_03.png) | 3 | Giữ: ngược sáng thấp gần điểm tụ làm người và xe tương phản thấp nhưng vẫn thấy đường bao; bóng dài phù hợp cảnh chiều. Người lộ toàn thân nên không bật occluded do ngược sáng. |
| [g4_04.png](../ai_images/g4_04.png) | 3 | Giữ: sương mù và người áo vàng bị car sát lề che từ thân xuống chân. Box person chỉ bao đầu, phần vai/thân và tay lộ ra; bus và car không bị gán nhầm lớp. |
| [g4_05.png](../ai_images/g4_05.png) | 4 | Giữ: ngược sáng buổi sáng có haze nhẹ, hai người phía phải trong đó một người bị thân cây che, bus phía trước và sedan đỗ trái. Box người sau cây chỉ bao phần lộ cạnh thân cây; không coi bóng cây trên đường là vật thể hoặc mask. |
| [g5_01.png](../ai_images/g5_01.png) | 10 | Giữ: giờ tan tầm, nhiều xe và nhiều người với occlusion tự nhiên. Có thêm xe con chỉ lộ một phần ở giữa hàng xe, đã phóng lớn để rà và bổ sung box; bỏ qua các hình người quá nhỏ ở nền. |
| [g5_02.png](../ai_images/g5_02.png) | 9 | Giữ: hàng xe và bus giờ cao điểm, hai người đi bộ nhìn rõ và hai người lái xe máy; một đầu người lộ trên nóc ô tô được bổ sung box person sau khi rà ảnh. Số xe nhìn thấy không hoàn toàn khớp số lượng trong prompt; đếm và gán theo ảnh thực. |
| [g5_03.png](../ai_images/g5_03.png) | 11 | Giữ: giao lộ đông xe, bốn người đi bộ và hai người lái xe máy rõ; bus, ba xe chính và phần xe cắt mép trái. Gán người lái xe máy theo phần cơ thể nhìn thấy, không bao bánh xe; người đi bộ bị người/xe gần camera che được bật occluded. Các xe máy đỗ ở nền không gán nhãn. |
| [g5_04.png](../ai_images/g5_04.png) | 9 | Giữ: giờ tan tầm lúc chạng vạng có bus và hàng ô tô, bốn người ở phía phải cùng một người chỉ lộ nửa thân giữa xe bên trái. Người nhỏ bên trái được xác nhận bằng ảnh phóng lớn và bổ sung box, thay vì chỉ gán bốn người trong prompt. Xe SUV bị cắt mép trái. |
| [g5_05.png](../ai_images/g5_05.png) | 10 | Giữ: giờ tan tầm sau mưa, bốn ô tô, bus, ba người đi bộ và hai người lái xe máy. Người cầm ô bị che đầu/phần thân nên chỉ bao phần cơ thể nhìn thấy; không bao ô vào box person. Không gán xe máy; phản chiếu chân/xe trên đường không tính thành đối tượng mới. |

## Lỗi thường gặp và giới hạn ở ảnh AI

1. **Prompt không bảo đảm số lượng và mức che chính xác.** Có ảnh người lộ gần toàn thân dù prompt yêu cầu che một phần, hoặc thêm người/xe ở nền. Vì vậy phải đếm và gán nhãn trên ảnh, không dựa trên câu mô tả.
2. **Chữ, biển số và chi tiết hình học nhỏ không có độ tin cậy như ảnh thật.** Biển hiệu/biển số có thể trông hợp lý nhưng không được dùng làm nhãn OCR hay dữ liệu định danh; tay, chân, bánh xe và tiếp xúc đường được rà ở ảnh lớn. Lô được giữ không có biến dạng nặng khiến mất khả năng nhận diện ba lớp, nhưng chưa có đánh giá chuyên gia độc lập.
3. **Phản chiếu, kính xe và thời tiết làm biên vật khó xác định.** Ảnh đêm mưa và sương có chi tiết mờ; cần phân biệt vật thật, bóng/phản chiếu và phần bị che. Box là nhãn trực quan do trợ lý tạo, không phải ground truth tự sinh từ mô phỏng.
4. **Độ đa dạng vẫn có giới hạn.** 25 ảnh tổng hợp chưa đại diện cho toàn bộ đường phố Việt Nam; các cảnh ngõ, bus và bảng hiệu vẫn có mô típ lặp lại. Không kết luận mô hình huấn luyện trên tập này sẽ tốt hơn khi chưa có thí nghiệm.

## So với ảnh CARLA, ảnh AI hơn gì và kém gì

| Tiêu chí | Ảnh AI trong lô này | Lô CARLA đã review |
|---|---|---|
| Bối cảnh | Có ngõ hẹp, nhà phố, dây điện, trang phục và giao thông mang đặc trưng Việt Nam | Có đổi vị trí Town03 nhưng cùng bus/nhân vật đồ nâu và bố cục ngang lặp lại |
| Điều kiện khó | Có trẻ ở mép bus, người bị xe che, ngược sáng, sương và giờ đông xe; bổ sung chỗ thiếu trong lô CARLA | 32 nhãn person ở 30 ảnh đều có visibility từ 0,999–1,000; thiếu người bị che thực sự |
| Cảm giác ảnh | Vật liệu, cây, ánh sáng và mặt đường thường tự nhiên hơn; vẫn phải rà tiếp đất và các chi tiết nhỏ | Nhiều ảnh có xe buýt trông treo khỏi đường hoặc giao với cây/dải phân cách |
| Nhãn | Phải gán và kiểm tra box sau khi sinh; có sai số quan sát, không có mask/depth/calibration tự động | Có instance/semantic 3 lớp, box và visibility từ mô phỏng; có thể truy vết actor tốt hơn |
| Tái lập và điều khiển | Lưu được prompt nhưng không có seed/model cụ thể từ công cụ để tái tạo pixel hay đo khoảng cách vật lý | Kịch bản có seed, thông số camera, thời tiết và actor; phù hợp kiểm soát biến và lặp lại khi môi trường được lưu |

Ảnh AI được dùng để bổ sung đa dạng, không thay thế dữ liệu thật hoặc bằng chứng đánh giá mô hình. Báo cáo CARLA riêng ở [carla_review.md](carla_review.md).
