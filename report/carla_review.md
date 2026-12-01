# Report review lô ảnh CARLA

Kịch bản đối chiếu: [S-01 trong SCENARIO.md](../SCENARIO.md). Review trực tiếp 30 ảnh RGB và 30 ảnh overlay đúng danh sách dưới đây; số đo box, instance ID và visibility lấy từ [labels_carla/objects.json](../labels_carla/objects.json), theo [quy ước nhãn của bài](../labels_carla/README.md).

Nhận xét độ sát box/mask dưới đây ở mức quan sát ảnh và overlay, không phải phép đo IoU với bộ nhãn người sửa độc lập. Visibility mô tả phần nhìn thấy do che khuất, không đo độ sáng; người tối vẫn có thể có visibility gần 1. Box bao phần nhìn thấy, nên không kéo box/mask qua vùng bị che. Các kích thước là rộng×cao theo pixel trên ảnh 960×540. Không dùng nhãn cũ `data/class_pack/road/qc/v1.json`.

Các đề xuất đổi tham số là cấu hình nên thử ở lần chạy sau, chưa phải kết quả đã chạy. Từ ảnh tĩnh không xác minh được seed, phiên bản CARLA, khoảng cách theo mét, tốc độ hay tổng số actor trên bản đồ; “tối đa 40 xe, 20 người” không có nghĩa phải xuất hiện đủ trong mỗi ảnh.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- **Hiện trạng:** Xe buýt nằm gần ngang đường ở giao lộ có nhà đỏ bên trái, người ở trước nửa phải thân xe. Trời tối và mặt đường có phản chiếu phù hợp một phần S-01, nhưng hai bánh xe trông hở khỏi đường; người đã lộ toàn thân, chưa thể hiện thời điểm bất ngờ xuất hiện từ vùng xe che.
- **Nhận xét nhãn:** Bus #1 có visibility=0,986, person #3 có visibility=1,000 và box 42×128 px, đều có mask/box tương ứng vật nhìn thấy. Box xe chứa vùng nền quanh gương và dưới thân do hình dạng xe, chưa phải bằng chứng box sai; các car có bbox=null không nên tự bổ sung chỉ vì có trong danh sách metadata.
- **Cần cải thiện kịch bản:** Căn cao độ xe theo mặt đường tại bánh và kiểm tra trạng thái vật lý trước khi chụp. Đặt điểm xuất hiện của người sau mép đầu xe khoảng 0,5–1 m rồi lấy các frame lúc vừa ló ra; bổ sung một xe con nhìn thấy ở làn bên cạnh.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- **Hiện trạng:** Xe buýt gần như chắn ngang toàn bộ đường, người mặc đồ nâu ở phía trước nửa phải xe; mặt đường có phản chiếu và nền trời tối, phù hợp một phần S-01. Tuy nhiên cây trên dải phân cách giao vào thân/cửa sổ xe và bánh xe trông không tiếp đất tự nhiên; mưa chưa thể hiện rõ thành hạt.
- **Nhận xét nhãn:** Box/mask person #3 ôm được đầu, thân và chân (48×145 px, visibility=1,000). Mask bus #1 chừa phần cây che phía trái, visibility=0,938 phù hợp việc xe không hoàn toàn lộ ra; box bao cả gương bên phải nên có vùng nền bên trong là bình thường. Chưa thấy đối tượng đủ rõ nào khác cần bổ sung nhãn.
- **Cần cải thiện kịch bản:** Dịch xe buýt ra khỏi cây và dải phân cách, đặt bánh theo cao độ mặt đường thay vì giữ độ cao cố định. Giữ một biến thể cây che xe nhưng không xuyên hình học; bổ sung frame người vừa xuất hiện ở mép xe và tăng độ rõ của mưa, thay vì chỉ có mặt đường bóng.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- **Hiện trạng:** Giao lộ rộng, xe buýt nằm ngang và người ở trước phần giữa xe, hướng nhìn/người khác với nhiều ảnh quay sang phải. Có đèn đường và mặt đường ẩm nhưng giao thông rất thưa; hai bánh xe tách khỏi mặt đường rõ, làm giảm tính chân thực của S-01.
- **Nhận xét nhãn:** Hai đối tượng nhìn thấy đều có nhãn: bus #1 visibility=0,987 và person #3 visibility=0,999, box người 40×120 px. Mask đỏ theo phần người lộ trước thân xe, không có dấu hiệu người bị xe che đáng kể; không nên mô tả đây là ca người bị che nặng.
- **Cần cải thiện kịch bản:** Hiệu chỉnh cao độ xe theo điểm tiếp xúc bánh–đường ở giao lộ. Đổi điểm bắt đầu đường đi bộ sang sau đầu xe buýt, lấy cả lúc mới ló ra và lúc đã sang làn; thêm xe nền nhìn thấy để có nhiều tương tác hơn.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- **Hiện trạng:** Có cây lớn bên trái, người gần dải phân cách trước bánh sau xe buýt và một ô tô đỏ bên phải giao lộ. Bối cảnh tối, đường phản sáng và có người ở phía trước xe phù hợp một phần S-01; tuy nhiên xe buýt có biểu hiện treo khỏi mặt đường, còn ảnh chưa thể hiện giai đoạn người vừa xuất hiện từ vùng che.
- **Nhận xét nhãn:** Bus #1 (visibility=0,926) bị cây che ở mép trái, person #3 (44×123 px, visibility=1,000) và car #16 bên phải (129×39 px, visibility=1,000) đều được thể hiện trong overlay. Box xe con đủ lớn để giữ; không được bỏ xe đỏ chỉ vì nằm ngoài tương tác chính.
- **Cần cải thiện kịch bản:** Đặt xe buýt nằm trên phần đường, tránh giao cây/dải phân cách và hiệu chỉnh cao độ bánh. Dời điểm sang đường về phía đầu xe; giữ xe đỏ làm tương tác nền nhưng thay đổi khoảng cách và thời điểm xuất hiện để tạo ca xe–người đa dạng.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- **Hiện trạng:** Xe buýt rất lớn trong khung, nền là quảng trường/vỉa hè có chậu cây; người ở trước giữa thân xe, mặt đường sáng và có phản chiếu. Xe buýt gần ngang đường nhưng bánh lơ lửng rõ, còn tình huống người ló ra từ sau xe chưa được thể hiện trong ảnh này.
- **Nhận xét nhãn:** Person #3 có box 46×156 px và visibility=0,999; bus #1 visibility=0,987, hình bao nhìn chung theo vật. Car #4 chỉ lộ dải 77×5 px dưới xe buýt, visibility=0,012: đây là nhãn mô phỏng của phần còn thấy, không phải một xe nhìn rõ. Nên tách ca này khỏi đánh giá box thông thường hoặc lọc theo chính sách kích thước/visibility đã công bố.
- **Cần cải thiện kịch bản:** Giảm độ lớn xe trong ảnh bằng cách kiểm tra lại khoảng cách camera–xe theo mục tiêu 10–12 m, không suy ra khoảng cách thật chỉ từ ảnh. Sửa tiếp đất, thêm frame xe con lộ nhiều hơn và frame người ở mép che khuất; giữ riêng bản che nặng nếu mục tiêu là thử độ khó.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- **Hiện trạng:** Xe buýt chắn đường ở đoạn có nhà mái đỏ và lan can bên phải; người mặc đồ nâu nằm trước nửa phải thân xe. Đường ướt, trời tối phù hợp một phần S-01, nhưng cảnh gần như chỉ có hai đối tượng chính và bánh xe có khoảng hở với mặt đường.
- **Nhận xét nhãn:** Bus #1 visibility=0,985 và person #3 visibility=1,000; box người 44×138 px bao được đầu đến bàn chân. Overlay không cho thấy người bị thân xe che; không có ô tô nào đủ rõ để xác nhận thiếu nhãn trong khung này.
- **Cần cải thiện kịch bản:** Hiệu chỉnh vị trí xe trên cao độ đường cong và thêm các thời điểm người đi qua mép đầu xe, thay vì chỉ đứng trước thân. Cho một xe nền xuất hiện ở làn đối diện và tăng biến thiên tư thế/nhân vật để tránh lặp mẫu.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- **Hiện trạng:** Có xe con bị cắt ở mép trái, xe buýt ở giữa và người trước thân xe; nền là tòa nhà đỏ. Mặt đường có phản chiếu đỏ và ánh đèn, nhưng xe buýt vẫn trông nổi khỏi đường; ảnh có giao thông đa dạng hơn các ảnh chỉ có xe buýt và một người.
- **Nhận xét nhãn:** Bus #1 và person #3 có box/mask phù hợp ở mức xem overlay. Car #12 ở mép trái có box 207×71 px, visibility=0,935: giữ phần trong ảnh, không kéo box ra ngoài biên. Car #7 dưới xe buýt chỉ còn 82×18 px, visibility=0,183; cần đánh dấu là ca che nặng/nhỏ và cân nhắc lọc khỏi tập box thông thường.
- **Cần cải thiện kịch bản:** Sửa tiếp đất xe buýt; điều chỉnh xe #7 để có thêm mẫu lộ khoảng nửa thân. Giữ một số xe bị cắt mép như #12 nhưng thêm bản thấy đầy đủ để cân bằng; bố trí người ở sát mép xe buýt trước khi ra làn.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- **Hiện trạng:** Cảnh nằm trong hầm/đoạn dưới cầu, đèn trần và tường tạo vùng sáng mạnh trên xe và mặt đường. Người ở trước nửa trái xe buýt, nhìn rõ toàn thân; ánh sáng nhân tạo phù hợp cảnh tối nhưng ảnh này không cung cấp bằng chứng trực tiếp về mưa ngoài trời, bánh xe còn thiếu tiếp xúc tự nhiên.
- **Nhận xét nhãn:** Person #3 49×138 px, visibility=1,000 và bus #1 visibility=0,986 được bao tương ứng phần nhìn thấy. Car #2 chỉ có dải 38×9 px ở bên trái dưới thân xe, visibility=0,031: không nên tính đây là mẫu ô tô rõ; cần chính sách lọc/nhóm che nặng riêng.
- **Cần cải thiện kịch bản:** Sửa cao độ xe trong hầm, chuyển điểm người xuất hiện về mép đầu xe. Bổ sung cặp cảnh ngoài hầm có mưa nhìn thấy và cảnh trong hầm làm đối chứng ánh sáng; điều chỉnh xe con để lộ đủ đặc trưng thay vì một dải vài pixel.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- **Hiện trạng:** Xe buýt đặt chéo nhẹ ngang đoạn đường cạnh tòa nhà trắng có nhiều cửa sổ/điều hòa; người đi trước nửa phải thân xe. Đường phản sáng nhưng rất ít tương tác nền, bánh xe nhất là phía phải có khoảng hở với đường, nên mới đạt bố cục cơ bản của S-01.
- **Nhận xét nhãn:** Bus #1 visibility=0,988 và person #3 visibility=1,000; box người 43×133 px theo toàn thân nhìn thấy. Mask bus giữ cả vùng cửa kính thuộc xe, không nên nhầm nội thất thấy qua kính với vật thể độc lập bị bỏ nhãn. Chưa thấy lỗi thiếu nhãn rõ ràng ở vật ngoài xe.
- **Cần cải thiện kịch bản:** Hiệu chỉnh xe theo cao độ làn đường và kiểm tra khoảng cách bánh với mặt đường. Thêm người ở sau đầu xe với mức che khác nhau, xe con ở giao lộ và biến thiên cường độ mưa để cảnh không chỉ là xe buýt/người trên đường bóng.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- **Hiện trạng:** Đường cong có đảo cỏ bên phải, xe buýt nằm ngang với bánh phía đầu xe ở trên vùng bó vỉa/cỏ, người ở trước bánh còn lại. Trời tối nhưng cảnh chỉ có xe buýt và một người rõ; tư thế xe so với đường cong thiếu tự nhiên, chưa cho thấy tình huống ló ra trước đầu xe.
- **Nhận xét nhãn:** Bus #1 visibility=0,980 và person #3 visibility=1,000 (45×129 px) có box/mask bám vật ở mức xem overlay. Bánh xe bị người đứng trước che một phần nhưng người không bị xe che; không đảo ngược quan hệ che khuất này khi nhận xét nhãn.
- **Cần cải thiện kịch bản:** Đổi vị trí spawn xe sang phần lòng đường phẳng, dịch khỏi đảo cỏ khoảng 1–2 m rồi căn lại cao độ bánh. Giữ đường cong làm biến thể nhưng đổi điểm sang đường về mép đầu xe và thêm mẫu người lộ 25%, 50%, 100%.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- **Hiện trạng:** Nền khu dân cư có tường gạch và cột đèn bên phải, người nằm trước giữa xe buýt. Bầu trời tối, mặt đường phản sáng nhẹ nhưng dấu hiệu hạt mưa yếu; bánh xe tách khỏi đường, còn bố cục hai vật chính lặp lại với nhiều ảnh khác.
- **Nhận xét nhãn:** Person #3 có box 38×115 px và visibility=1,000, đủ lớn để giữ. Bus #1 visibility=0,989; mask người được tách khỏi vùng bus trong overlay, chưa thấy lỗi box thừa/thiếu lớn hoặc đối tượng ngoài xe bị bỏ sót rõ ràng.
- **Cần cải thiện kịch bản:** Sửa tiếp đất xe, đổi blueprint/trang phục và tư thế người thay vì lặp nhân vật đồ nâu. Thử precipitation 42→65 ở một biến thể ngoài trời, giữ bản 42 làm đối chứng và kiểm tra mưa có thực sự nhìn thấy dưới đèn.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- **Hiện trạng:** Xe buýt chiếm phần lớn bề ngang ảnh cạnh dãy nhà cao, người đứng trước bánh phía trái ảnh và lộ toàn thân. Đường ẩm có phản sáng, nhưng bánh và bóng đổ cho cảm giác xe treo. Đã có bố cục người ở phía trước xe như S-01; phần còn thiếu là biến thể người vừa xuất hiện từ vùng xe che.
- **Nhận xét nhãn:** Bus #1 visibility=0,978, person #3 visibility=1,000 với box 52×146 px; box/mask giữ đúng phần nhìn thấy. Không có ô tô nào đủ rõ trong ảnh để kết luận thiếu nhãn; mật độ actor toàn bản đồ không thể suy ra từ hai box trong khung.
- **Cần cải thiện kịch bản:** Kiểm tra vị trí xe so với khoảng cách mục tiêu 10–12 m, hiệu chỉnh tiếp đất. Đổi tọa độ bắt đầu của người từ vùng bánh sau sang sau đầu xe 0,5–1 m; thêm xe ở làn đối diện để tạo mẫu có ô tô nhìn thấy.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- **Hiện trạng:** Xe buýt nằm sát tường đá bên phải, ánh đèn tạo mảng sáng lớn trên tường; người ở trước giữa thân xe. Mặt đường có vệt phản chiếu nhưng xe vẫn trông lơ lửng. Phía trái chỉ lộ một phần xe con, nên mật độ giao thông nhìn thấy thấp dù metadata có nhiều actor.
- **Nhận xét nhãn:** Bus #1 visibility=0,989 và person #3 36×113 px, visibility=1,000 có hình bao hợp lý. Car #2 còn dải 80×6 px, visibility=0,028: nên nhóm che nặng/lọc theo chính sách. Car #17 còn 23×29 px, visibility=0,265 ở mép trái xe buýt: có thể giữ như ca khó, tránh kéo box sang vùng bị xe buýt che.
- **Cần cải thiện kịch bản:** Dịch xe buýt khỏi tường khoảng 1 m, căn bánh xuống mặt đường và bố trí lại xe con để thu thêm visibility mục tiêu 0,5–0,8. Lấy thêm frame người ở mép đầu xe thay vì chỉ toàn thân trước giữa xe.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- **Hiện trạng:** Xe buýt nằm ngang đoạn có tường đá, người ở trước nửa trái và xe con đỏ ở sát mép phải. Đường tối có ánh đèn và phản chiếu, nhưng xe buýt chưa tiếp đất tự nhiên; xe đỏ tăng độ đa dạng giao thông so với các ảnh chỉ có hai vật.
- **Nhận xét nhãn:** Person #3 48×140 px, visibility=1,000 và bus #1 visibility=0,987 có box/mask theo vật. Car #14 có box 181×59 px, visibility=0,968, chạm biên x=960: giữ box phần trong ảnh, phân biệt bị cắt mép với che khuất; chưa thấy cần mở box ra ngoài ảnh.
- **Cần cải thiện kịch bản:** Căn cao độ xe buýt, đổi vị trí xe đỏ để có cả mẫu nằm gọn trong khung và mẫu bị cắt mép. Thử yaw xe buýt lệch ±15° quanh bố trí ngang đường và điểm người xuất hiện ở mép xe để tăng biến thiên phối cảnh/che khuất.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- **Hiện trạng:** Người nằm ở gần bánh đầu xe buýt phía phải ảnh, sát tường đá có đèn chiếu; đây là vị trí gần vùng đầu xe hơn nhiều ảnh khác. Tuy nhiên người đã hiện đầy đủ, bánh xe vẫn có khoảng hở và mưa chủ yếu được gợi qua đường bóng, nên S-01 mới đạt một phần.
- **Nhận xét nhãn:** Person #3 có box 38×122 px và visibility=0,999; bus #1 visibility=0,981. Mask đỏ tách được tay/chân khỏi xe và đường; giá trị gần 1 cho thấy người hầu như không bị che, không nên gán nhận xét che nặng chỉ vì box người chồng lên box xe.
- **Cần cải thiện kịch bản:** Giữ bố cục gần đầu xe nhưng dịch điểm bắt đầu của người lùi sau mép xe 0,5–1 m; chụp lúc mới thấy đầu/thân rồi lúc toàn thân. Dịch xe ra xa tường và căn bánh; thử một bản mưa 65 thay cho 42 để so sánh độ rõ của thời tiết.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- **Hiện trạng:** Có hai người: người đồ nâu trước bánh đầu xe và người áo xanh ở vỉa hè cạnh ghế/thùng rác. Xe buýt chắn ngang, đường có phản chiếu, nhưng cả hai người đều lộ rõ; người thứ hai không ở sau xe buýt như biến thể che khuất được gợi ý trong S-01.
- **Nhận xét nhãn:** Hai person được gán riêng: #3 48×145 px, visibility=0,999; #7 53×187 px, visibility=1,000. Bus #1 visibility=0,978; mask hai người tách biệt, không gộp người vỉa hè vào xe hoặc đồ vật cạnh ghế. Nên giữ cả hai vì đều nhìn rõ và đủ lớn.
- **Cần cải thiện kịch bản:** Giữ người áo xanh làm biến thể nhiều người, đồng thời thêm một bản cho người này xuất hiện từ sau đầu xe với visibility khoảng 0,3–0,6. Sửa tiếp đất xe buýt và thay đổi cự ly hai người để có tương tác khác nhau, tránh chỉ thêm người đứng tĩnh trên vỉa hè.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- **Hiện trạng:** Xe buýt lớn, đặt chéo nhẹ trước nền tường gạch và nhà mái ngói; người đồ nâu ở trước bánh phía trái ảnh. Xe có khoảng hở dưới bánh và thân, người đã thấy toàn thân; bề mặt đường sáng ẩm nhưng chưa có tín hiệu mưa rõ, cảnh ít giao thông.
- **Nhận xét nhãn:** Bus #1 visibility=0,984 và person #3 visibility=1,000, box người 53×148 px. Box người bao bàn chân và phần tay nhìn thấy, mask bus không phủ lên người. Không thấy xe con đủ rõ để khẳng định thiếu nhãn trong ảnh này.
- **Cần cải thiện kịch bản:** Căn xe theo cao độ thực của làn và thử dịch camera/xe để giảm việc xe chiếm gần hết bề ngang. Đặt người bắt đầu phía đầu xe thay vì bánh sau, thêm một xe con nhìn thấy và đa dạng màu/trang phục người.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- **Hiện trạng:** Xe buýt chiếm phần lớn khung ở đoạn có cây, hàng rào trắng và vạch mũi tên rẽ; người nằm trước nửa phải xe. Trời tối, đường phản sáng, nhưng bánh xe lơ lửng và chỉ có một người rõ; ảnh chưa thể hiện được giai đoạn người bị xe che trước khi băng ra.
- **Nhận xét nhãn:** Bus #1 visibility=0,986 và person #3 visibility=1,000; box người 52×163 px, lớn hơn nhiều ảnh trong lô. Hình bao khớp mức nhìn thấy, không có cơ sở kéo mask người sang phần thân xe chỉ vì hai box giao nhau.
- **Cần cải thiện kịch bản:** Sửa cao độ xe rồi kiểm tra lại khoảng cách camera–xe theo mục tiêu 10–12 m. Giữ vạch rẽ làm biến thể nền, thêm người nhỏ/xa hơn và các frame che 50% để giảm thiên lệch về đối tượng lớn, lộ rõ.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- **Hiện trạng:** Giao lộ rộng có nhiều đèn tín hiệu đỏ và nhà sáng đèn, người đứng trước giữa xe buýt. Mặt đường có vùng phản chiếu, trời tối nhưng hạt mưa khó thấy; hai bánh xe chưa chạm đường tự nhiên và giao thông nhìn thấy rất thưa so với mục tiêu đa dạng ca nguy hiểm.
- **Nhận xét nhãn:** Person #3 có box hẹp 27×126 px do tư thế nhìn nghiêng, visibility=1,000; không nên tự nới ngang box nếu phần nhìn thấy vẫn nằm gọn. Bus #1 visibility=0,988; chưa thấy lỗi thiếu vật rõ ràng ngoài hai đối tượng chính.
- **Cần cải thiện kịch bản:** Hiệu chỉnh cao độ xe, đổi góc hướng người để có cả thân nghiêng và thân rộng. Thêm xe con ở nhánh giao lộ và thử hai mức mưa 42/65, giữ thông số camera S-01 cố định để so sánh ảnh hưởng thời tiết.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- **Hiện trạng:** Cảnh dưới kết cấu cầu cạn sáng màu, xe buýt chắn ngang giữa các trụ và người ở trước nửa phải thân xe. Đường bóng và ánh sáng mạnh từ phía trên tạo tương phản, nhưng đây không phải cảnh mưa ngoài trời nhìn rõ; bánh xe vẫn trông treo trên đường.
- **Nhận xét nhãn:** Bus #1 visibility=0,986, person #3 visibility=1,000 với box 41×128 px; box/mask theo vật nhìn thấy. Trụ cầu ở bên phải không che người trong ảnh này, không nên gọi người bị che bởi trụ chỉ vì xuất hiện cùng cảnh.
- **Cần cải thiện kịch bản:** Kiểm tra xe không giao vào trụ/bó vỉa, căn bánh và chụp sau khi ổn định vật lý. Dùng trụ cầu làm vật che có chủ đích ở một biến thể riêng, lấy người lộ 25%, 50%, 100%; bổ sung bản ngoài cầu để kiểm tra tín hiệu mưa.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- **Hiện trạng:** Xe buýt lớn dưới cầu/đường trên cao, người trước nửa trái và đầu xe con có đèn sáng ló ở mép trái xe buýt. Đường phản sáng, trời tối; có tương tác nhiều xe nhưng xe buýt vẫn thiếu tiếp xúc mặt đường và người chính lộ toàn thân.
- **Nhận xét nhãn:** Bus #1 visibility=0,985 và person #3 54×154 px, visibility=1,000 được bao tương ứng vật. Car #4 chỉ lộ phần trước, box 129×77 px, visibility=0,580: giữ box phần nhìn thấy. Car #2 còn 6×2 px, visibility=0,001: gần như không có đặc trưng, nên lọc/nhóm bỏ qua trong đánh giá box thông thường.
- **Cần cải thiện kịch bản:** Sửa tiếp đất xe buýt; điều chỉnh khoảng cách xe #4 để có thêm mẫu lộ nửa xe và cả xe. Với xe #2, lấy frame khác khi visibility đạt ít nhất khoảng 0,3 nếu cần mẫu có thể nhận diện; đổi điểm người xuất hiện về mép đầu xe.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- **Hiện trạng:** Trong hầm, cột lớn bên trái che một phần đuôi xe buýt; người ở trước vùng bánh đầu xe và vẫn nhìn thấy toàn thân. Đèn hầm làm mặt đường/tường rất sáng trong khi cửa kính xe tối; phù hợp bài kiểm tra ánh sáng và che xe, nhưng chưa phải ca người bị che bởi xe buýt.
- **Nhận xét nhãn:** Bus #1 visibility=0,862: mask chừa đúng vùng cột, box vẫn bao hai cực trị của phần xe còn thấy. Person #3 44×137 px, visibility=1,000 có hình bao riêng. Không gán mask bus lên cột và không coi phần xe sau cột là nhãn bị thiếu.
- **Cần cải thiện kịch bản:** Dịch camera hoặc xe ngang khoảng 0,5 m mỗi lần để tạo mức cột che xe khác nhau, nhưng tránh xe giao vào cột. Đặt một bản người sau mép đầu xe thay vì trước bánh; thêm cặp cảnh ngoài hầm cùng bố cục để tách ảnh hưởng ánh sáng và mưa.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- **Hiện trạng:** Xe buýt nằm ngang ở phố dưới cầu cạn, bên phải là tòa nhà đỏ và phía trái có ghế/hàng rào cây. Người ở giữa ảnh trước thân xe; ánh sáng phản trên đường khá rõ nhưng bánh xe có khoảng hở, còn tình huống chính lặp lại kiểu một người đã lộ toàn thân.
- **Nhận xét nhãn:** Person #3 49×153 px, visibility=1,000 và bus #1 visibility=0,984 có box/mask tương ứng hình người/xe. Ghế và cây không thuộc ba lớp cần review, nên việc không có box cho chúng không phải lỗi bỏ sót nhãn.
- **Cần cải thiện kịch bản:** Hiệu chỉnh cao độ xe dưới cầu và kiểm tra va chạm với vỉa hè. Thử yaw tương đối 75°, 90°, 105° thay cho chỉ gần ngang; đổi điểm người sang mép đầu xe và thay blueprint người ở một phần mẫu để tăng đa dạng.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- **Hiện trạng:** Cột hầm lớn ở giữa ảnh che phần giữa xe buýt; người đồ nâu đứng trước mặt cột nên rất tối, khó tách khỏi nền. Đây là ca khó do thiếu sáng/tương phản của người và che khuất xe, không phải bằng chứng người bị cột che gần hết; bánh đầu xe còn treo trên đường.
- **Nhận xét nhãn:** Bus #1 visibility=0,660, mask tách thành hai vùng hai bên cột là hợp lý với phần nhìn thấy. Person #3 có box 53×150 px, visibility=1,000; silhouette vẫn ở trước cột. Giữ người như mẫu thiếu sáng và rà ở ảnh gốc phóng lớn, không lọc chỉ vì tối hoặc nhầm visibility thấp.
- **Cần cải thiện kịch bản:** Giữ bản tối làm ca khó, thêm một bản tăng sáng vùng người khoảng 1 EV để đối chiếu. Dịch điểm người sang ngang 0,5–1 m hoặc đặt sau mép đầu xe để tạo che khuất thực, đồng thời sửa cao độ xe và kiểm tra giao hình với cột.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- **Hiện trạng:** Cảnh giao lộ tối có vạch qua đường rõ, người ở trước nửa phải xe buýt và xe con đỏ ló bên phải đầu xe. Mặt đường có phản sáng và ánh đèn xe, phù hợp bối cảnh tối ẩm, nhưng bánh xe buýt vẫn có khoảng hở; người chính chưa bị che.
- **Nhận xét nhãn:** Person #3 33×117 px, visibility=1,000 và bus #1 visibility=0,987 có hình bao hợp lý. Car #6 57×36 px, visibility=0,457 còn đủ phần nhìn thấy để giữ như ca che một phần. Car #2 chỉ 3×3 px, visibility=0,002, nên lọc/đánh dấu bỏ qua thay vì coi là mẫu ô tô hữu ích.
- **Cần cải thiện kịch bản:** Sửa tiếp đất, đặt điểm sang đường theo vạch và cho người xuất hiện từ sau đầu xe. Giữ xe #6 ở mức che khoảng nửa thân, thêm bản lộ đầy đủ; thay frame của xe #2 bằng lúc có kích thước/visibility đủ để nhận diện.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- **Hiện trạng:** Xe buýt chắn đường dưới cầu cạn, người nằm trước giữa xe; nền có trụ cầu, tường và đường kéo dài về trái. Đường phản sáng và cảnh tối nhưng xe buýt vẫn trông nổi khỏi mặt đường. Một ô tô ở rất xa phía trái chỉ còn dấu nhỏ, không làm cảnh thành giao thông dày.
- **Nhận xét nhãn:** Bus #1 visibility=0,987 và person #3 48×146 px, visibility=1,000 có box/mask theo vật. Car #4 có visibility=1,000 nhưng box chỉ 9×4 px: nhìn thấy hoàn toàn không có nghĩa là đủ lớn để huấn luyện nhận dạng. Nên bỏ qua đối tượng này trong tập box thông thường do kích thước, không vì che khuất.
- **Cần cải thiện kịch bản:** Sửa tiếp đất xe buýt và đưa xe #4 gần hơn để có thêm mẫu kích thước tối thiểu khoảng 20×20 px theo tiêu chí lọc đề xuất. Thêm người vừa ló ở mép đầu xe và một bản mưa ngoài cầu để bổ sung tình huống còn thiếu.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- **Hiện trạng:** Xe buýt bị khối tường/cột lớn bên trái che phần đuôi; người đứng sát mép khối che trước xe và rất tối, khó phân biệt với bánh phía sau. Đường có phản chiếu, đầu xe gần tường phải. Ảnh có độ khó ánh sáng rõ nhưng không cho thấy người bị xe buýt che.
- **Nhận xét nhãn:** Bus #1 visibility=0,797, box bắt đầu ở phần xe lộ ra x=342, phù hợp quy ước bao phần nhìn thấy. Person #3 29×131 px, visibility=1,000 vẫn có mask riêng trước nền tối; khó quan sát bằng mắt không đồng nghĩa mất nhãn hoặc bị che. Nên giữ như ca tương phản thấp và kiểm tra khi phóng lớn.
- **Cần cải thiện kịch bản:** Giữ bản tối, thêm bản tăng sáng khoảng 1 EV hoặc dịch người sang ngang 0,5 m để so sánh. Tạo riêng bản người thực sự ở sau mép xe với visibility khoảng 0,3–0,6, đồng thời kiểm tra tiếp đất và khoảng hở xe–tường.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- **Hiện trạng:** Xe buýt lớn ngang đường cạnh tòa nhà nhiều tầng, người đồ nâu ở trước bánh đầu xe và một người áo kẻ đứng xa trên vỉa hè phải. Trời tối, đường phản sáng; có hai người nhưng cả hai lộ rõ, còn xe buýt chưa chạm mặt đường tự nhiên.
- **Nhận xét nhãn:** Hai person có nhãn riêng: #3 53×152 px, visibility=1,000 và #29 40×92 px, visibility=0,999 ở sát mép phải. Bus #1 visibility=0,980. Người #29 đủ lớn để giữ; không bỏ người nền vì không tham gia trực tiếp vào tình huống băng qua đường.
- **Cần cải thiện kịch bản:** Sửa cao độ xe, giữ người xa làm biến thể kích thước. Thêm một bản cho người #29 xuất hiện từ sau xe hoặc di chuyển gần vùng mép đầu xe; thay trang phục/đường đi của người chính để giảm lặp cùng một nhân vật trong cả lô.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- **Hiện trạng:** Giao lộ có đảo giao thông nhỏ bên phải, người trước bánh phía trái ảnh và xe buýt gần ngang làn. Đường phản chiếu ánh đèn, nền trời tối nhưng hạt mưa chưa rõ; bố cục vẫn là một người lộ toàn thân trước thân xe, với khoảng hở không tự nhiên dưới bánh.
- **Nhận xét nhãn:** Person #3 có box 40×131 px và visibility=1,000; bus #1 visibility=0,982. Mask/box bám vật ở mức xem overlay; phần ánh sáng/bóng trên đường không phải vật thể để thêm nhãn. Chưa thấy đối tượng đủ rõ khác bị bỏ nhãn.
- **Cần cải thiện kịch bản:** Căn xe theo mặt đường ở giao lộ, tránh đặt bánh trên bó vỉa. Dời điểm người từ khu vực bánh sau sang phía đầu xe; thử yaw xe 90°±15° và thêm xe con ở nhánh bên để tạo mức che/lưu lượng nhìn thấy đa dạng hơn.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- **Hiện trạng:** Xe buýt ngang đường sát tường đá, người ở trước nửa phải xe và vùng tường phía đầu xe được chiếu sáng mạnh. Đường bóng, trời tối; xe buýt vẫn có dấu hiệu thiếu tiếp xúc mặt đường, còn ô tô chủ yếu bị xe buýt che nên tình huống ba lớp chưa phong phú.
- **Nhận xét nhãn:** Bus #1 visibility=0,985 và person #3 38×117 px, visibility=1,000 được bao phù hợp. Car #2 chỉ lộ dải 81×11 px, visibility=0,094 ở phía trái dưới xe buýt: nên tách nhóm che nặng/bỏ qua theo chính sách, không nới box thành toàn bộ chiếc xe bị khuất.
- **Cần cải thiện kịch bản:** Dịch xe buýt khỏi tường khoảng 1 m và căn lại bánh với mặt đường. Điều chỉnh thời điểm/khoảng cách xe con để thêm mẫu lộ 30–70%; chụp người lúc vừa ra khỏi mép đầu xe, đồng thời thử mưa 65 để có tín hiệu thời tiết rõ hơn bản hiện tại.

## Tổng kết cả lô

**Số liệu đối chiếu nhãn:** 30 ảnh đều có bus và người chính; tổng cộng 76 box khác null, gồm 30 `bus`, 32 `person`, 14 `car`. Chỉ 10/30 ảnh có ít nhất một car nhìn thấy theo metadata; 2/30 ảnh có hai người nhìn thấy (`8a6f0943.png`, `e04b23dc.png`). Toàn bộ 32 nhãn person có visibility từ 0,999 đến 1,000. Các con số này mô tả nhãn trong khung, không chứng minh lưu lượng toàn bản đồ.

- **3 vấn đề lặp lại nhiều nhất:**

  1. **Bố trí xe thiếu chân thực về tiếp xúc và hình học.** Nhiều ảnh có khoảng hở rõ giữa bánh xe buýt và đường, ví dụ `1351ff43.png`, `2b359456.png`, `a126bc19.png`, `d5f2d73a.png`. `097fbf54.png` còn có cây giao vào thân/cửa sổ; `506e3c94.png` đặt phần đầu xe ở vùng bó vỉa/đảo cỏ. Đây là vấn đề cảnh mô phỏng; box/mask bám vật vẫn không làm ảnh trở nên chân thực. Cần kiểm tra cao độ, va chạm và trạng thái vật lý trước khi thu ảnh.

  2. **Thiếu độ đa dạng về mức che khuất của người.** Đã có người phía trước xe buýt theo bố cục S-01, nhưng người chính #3 xuất hiện gần như toàn thân trong cả 30 ảnh; hai người phụ cũng có visibility gần 1. Không có person nhìn thấy nào có visibility dưới 0,999. `ba18d40f.png` và `dc597ecd.png` là người tối trước nền/cột, không phải người bị che nặng. Các ca che rõ chủ yếu rơi vào bus/car, nên mục tiêu nhận diện người bất ngờ xuất hiện từ vùng xe che còn thiếu dữ liệu.

  3. **Biến thiên cảnh và độ khó chưa cân bằng.** Có đổi địa điểm giữa khu dân cư, giao lộ, hầm và dưới cầu, nhưng vẫn lặp cùng kiểu xe buýt và nhân vật đồ nâu, góc ngang tương tự, trời tối và mặt đường phản sáng. Mưa nhìn thấy trực tiếp chưa rõ ở nhiều ảnh; đường ướt trong hầm không tự chứng minh cảnh mưa. Chỉ 10 ảnh có car nhìn thấy và nhiều car rất nhỏ/bị che, nên thiếu mẫu ô tô rõ, nhiều người và tương tác giao thông phong phú. Đây là đánh giá độ phủ trong ảnh, không phải kết luận tham số mật độ toàn bản đồ đã sai.

  **Nhóm car cần chính sách lọc riêng:** 8/14 box car có ít nhất một chiều dưới 20 px. Bảng này chỉ ra ca cần cân nhắc; ngưỡng khoảng 20×20 px được hướng dẫn cho ảnh AI, không tự áp thành yêu cầu sửa/xóa nhãn CARLA gốc.

  | Ảnh | Instance | Box rộng×cao | Visibility | Nhận xét |
  |---|---:|---:|---:|---|
  | `2b359456.png` | car #4 | 77×5 | 0,012 | Chỉ còn dải rất mỏng dưới xe |
  | `3c3a5540.png` | car #7 | 82×18 | 0,183 | Che nặng, chiều cao thấp |
  | `40394169.png` | car #2 | 38×9 | 0,031 | Phần còn thấy rất nhỏ trong hầm |
  | `659549ba.png` | car #2 | 80×6 | 0,028 | Dải mỏng dưới xe buýt |
  | `a3cc7d29.png` | car #2 | 6×2 | 0,001 | Gần như không có đặc trưng nhận diện |
  | `cac46a37.png` | car #2 | 3×3 | 0,002 | Chỉ còn vài pixel |
  | `d5f2d73a.png` | car #4 | 9×4 | 1,000 | Không bị che đáng kể nhưng quá xa/nhỏ |
  | `f49a4e3a.png` | car #2 | 81×11 | 0,094 | Phần lớn xe bị che |

- **Tình huống còn thiếu:**

  - Người mới ló đầu/thân/chân sau xe buýt, với nhiều mức visibility; cả chuỗi trước khi xuất hiện, đang ra khỏi vùng che và đã lộ toàn thân.
  - Nhiều kiểu nhân vật, kích thước, trang phục và tư thế; trẻ em xuất hiện sau xe buýt, nhiều người cùng lúc, người nhỏ/xa hơn. Không suy ra tuổi chính xác từ ảnh hiện tại.
  - Xe con nhìn rõ, bị che một phần và bị cắt mép có chủ đích; lưu lượng dày hơn trong vùng camera, thay vì chỉ có actor ngoài tầm nhìn hoặc vài pixel dưới bus.
  - Đêm mưa có tín hiệu rõ ở vùng ánh đèn, nước bắn và phản chiếu phù hợp; các cặp mưa nhẹ/nặng, ngoài trời/trong hầm, sương mù/ngược sáng để tách từng yếu tố khó.
  - Các góc xe buýt khác nhau, cự ly và nền mang đặc trưng đường phố Việt Nam; đây cũng là hướng bổ sung của phần ảnh AI, gồm ngõ hẹp và giờ tan tầm.

- **Đề xuất kịch bản cho lần chạy sau:**

  1. **Chốt lại baseline S-01:** giữ Town03, seed 1729, camera 960×540, FOV 90°, cao 1,6 m, trước xe 1,5 m, pitch −5° và khoảng cách xe buýt 10–12 m để so sánh. Đặt xe trên phần đường hợp lệ, căn cao độ theo bề mặt tại bánh; bật/kiểm tra vật lý và chờ xe ổn định trước thu ảnh. Loại cảnh xuyên cây/cột hoặc treo xe khỏi tập chính; giữ log lỗi riêng.
  2. **Chủ động lấy mẫu che khuất người:** đặt đường đi từ sau vùng đầu xe buýt ra làn camera; thay offset ngang theo bước khoảng 0,5 m và chụp theo pha tương tác. Thu các mức visibility mục tiêu 0,2–0,4; 0,4–0,7; 0,7–0,9 và trên 0,9. Lấy cả hai hướng đi và nhiều blueprint; trạng thái che hoàn toàn có thể dùng làm đối chứng nhưng không dựng box khi bbox=null.
  3. **Tạo biến thể có kiểm soát:** giữ một lượt đúng S-01 (sun altitude −8°, precipitation 42, cloudiness 66, fog 12), thêm các lượt đổi riêng mưa 20/65/80, sương 12/40 và thời điểm −8°/−15°. Thử yaw tương đối xe buýt 75°/90°/105°. Đây là mức thử nghiệm đề xuất; cần nhìn ảnh đầu ra để chọn, không coi trị số lớn hơn đương nhiên tốt hơn.
  4. **Tăng độ phủ lớp và bối cảnh:** vẫn tôn trọng mức tối đa 40 xe, 20 người, nhưng điều chỉnh spawn/tuyến để có xe con và người khác thật sự lọt camera. Giữ cả ca ô tô đầy đủ, che một phần và cắt mép; chốt quy tắc bỏ qua vật rất nhỏ/visibility thấp trước khi xuất tập huấn luyện. Không sửa nhãn gốc chỉ để làm thống kê đẹp hơn.
  5. **Kiểm tra trước khi chạy nhiều:** xem một lô thử nhỏ để kiểm tra tiếp đất, giao hình, mưa nhìn thấy và người có thật sự bị che. Sau đó thu lô lớn, kiểm tra mapping ảnh–mask–box và giữ tên ảnh/metadata để truy vết. Phần AI tiếp theo ưu tiên 5 nhóm G1–G5 trong đề; dùng kết quả review này làm căn cứ chọn biến thể, chưa coi ảnh AI là dữ liệu mô phỏng có ground truth tự động.
