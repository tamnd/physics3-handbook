---
title: Ghi chú
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/notes.md
source_hash: "9d38614f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Mặt Trời mờ đi trên giấy.** Nhiều năm liền, các mô hình khí hậu dùng tổng độ rọi Mặt Trời $\qty{1365.4}{W/m^2}$, lấy từ các bức xạ kế của thập niên 1990. Năm 2011, Greg Kopp và Judith Lean chỉ ra rằng bức xạ kế TIM trên vệ tinh SORCE cho $\qty{1360.8}{W/m^2}$ vào lúc Mặt Trời hoạt động yếu nhất năm 2008 [@kopp2011]. Các thử nghiệm trong phòng thí nghiệm cho thấy một phần lớn khoảng chênh đến từ ánh sáng tán xạ bên trong các bức xạ kế cũ. Mặt Trời không hề thay đổi. Năm 2015, IAU định ra giá trị danh định $\qty{1361}{W/m^2}$, cũng là giá trị dùng trong chương này [@prsa2016].

**Nhiệt kế bay quanh Mặt Trăng.** Bức xạ kế Diviner bay trên tàu Lunar Reconnaissance Orbiter từ năm 2009. Nó đo hồng ngoại của mặt đất ở nhiều dải sóng và đổi ra nhiệt độ. Qua nhiều năm, nó đã quan sát mọi nơi trên Mặt Trăng vào mọi giờ trong ngày Mặt Trăng [@williams2017moon]. @fig:ebl-moon dùng dải gần xích đạo.
:::

## Nguồn và tài liệu đọc thêm

- **Vật lí của cân bằng.** Pierrehumbert trình bày cân bằng năng lượng của Trái Đất và các hành tinh khác, nhiệt độ phát xạ, và bức xạ mặt trời tới theo vĩ độ và theo mùa [@pierrehumbert2010]. Sách cần nhiều toán hơn chương này.
- **Mặt Trời.** Kopp lưu bản ghi tổng hợp của tổng độ rọi Mặt Trời trên một trang mạng, kèm ghi chú về từng bức xạ kế [@kopp2025tsi]. Bài báo của Kopp và Lean giải thích vì sao giá trị này giảm xuống [@kopp2011].
- **Bản ghi CERES.** Loeb và các đồng nghiệp mô tả cách CERES biến ánh sáng mà các bức xạ kế của nó đo được thành các thông lượng hằng tháng ở đỉnh khí quyển [@loeb2018]. Kato và các đồng nghiệp mô tả các thông lượng ở bề mặt [@kato2018]. Bộ dữ liệu data/B2/ceres-ebaf của sách này chứa các giá trị trung bình theo vĩ độ và theo năm mà các hình sử dụng.
- **Mặt Trăng.** Williams và các đồng nghiệp lập bản đồ nhiệt độ của toàn bộ Mặt Trăng từ Diviner [@williams2017moon]. Bộ dữ liệu data/B2/diviner-equator giữ đường cong của xích đạo.
- **Nhiệt từ lòng đất.** Davies và Davies tập hợp các số đo dòng nhiệt từ lòng đất đi ra trên toàn Trái Đất [@davies2010].
- **Các hành tinh.** Các bảng dữ kiện của NASA cho quỹ đạo, ánh nắng, suất phản chiếu, khí quyển và nhiệt độ của mỗi hành tinh trên một trang [@williams2024mercury; @williams2024venus; @williams2024earth; @williams2025mars].
- **Nhiệt đi đâu.** Von Schuckmann và các đồng nghiệp cộng nhiệt lượng mà đại dương, đất liền, băng và không khí tích trữ từ 1960 tới 2020, kèm sai số của từng phần [@vonschuckmann2023]. Bài báo và số liệu của nó được công bố mở.

## Giới hạn của mô hình

- **Một nhiệt độ cho cả hành tinh.** @eq:ebl-te cho một con số duy nhất cho cả Trái Đất. Trái Đất thật có nhiệt độ riêng ở mỗi nơi và mỗi giờ, và @eq:ebl-means cho thấy trung bình của chúng không phải $T_\mathrm{e}$.
- **Một vật đen.** Nhiệt độ phát xạ coi Trái Đất là một vật đen. Hồng ngoại đi ra đến từ mặt đất, không khí và mây ở nhiều độ cao, và phổ của nó không phải phổ của một vật đen duy nhất. Chương 3 lần theo nguồn gốc của nó.
- **Suất phản chiếu không đổi.** Suất phản chiếu đổi theo mây, băng và góc chiếu của Mặt Trời. Một hành tinh nóng lên sẽ làm tan băng và thay đổi mây của nó, nên $\alpha$ không cố định khi $T$ thay đổi.
- **Các giá trị bề mặt.** Suất phản chiếu của các bề mặt trong @fig:ebl-surfaces lấy từ các mô hình khí quyển chạy với mây, hơi nước và bụi đo được, không phải từ phép đo trực tiếp mặt đất [@kato2018].
- **Sự cân bằng của bản ghi.** Tự các bức xạ kế của CERES không đủ chính xác để đo một khoảng chênh $\qty{1}{W/m^2}$. Bản ghi dịch các thông lượng của nó, trong phạm vi sai số, sao cho khoảng chênh khớp với lượng nhiệt mà đại dương tích được từ tháng 7 năm 2005 đến tháng 6 năm 2015 [@ceres2026dqs]. Vì vậy độ lớn của khoảng chênh đến từ đại dương, còn sự thay đổi của nó từ năm này sang năm khác đến từ các bức xạ kế.
- **Mặt Trăng.** Mô hình không có nhiệt dung đặt ban đêm ở độ không tuyệt đối. Mặt đất thật tích nhiệt vào ban ngày, nên mô hình sai đối với trung bình của $T$.
- **Một lớp đại dương.** @eq:ebl-relax coi khí hậu là một lớp xáo trộn duy nhất phủ khắp Trái Đất. Đất liền tích trữ ít nhiệt hơn nhiều, còn đại dương sâu thì nhiều hơn nhiều, qua hàng thế kỉ. Một mô hình hai lớp, gồm lớp xáo trộn và đại dương sâu, cho một sự nóng lên nhanh qua vài năm và một sự nóng lên chậm qua nhiều thế kỉ.
- **Lại là vật đen.** Độ dốc $\lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3$ là của vật đen. Hơi nước, băng và mây thay đổi theo nhiệt độ, và độ dốc thật nhỏ hơn. Chương 3 tìm ra nó.
- **Thí nghiệm.** Chiếc lon mất một ít nhiệt ngay cả trong mấy phút đầu, và hệ số hấp thụ của lớp sơn là một giá trị mô hình. Đồ thị Langley giả thiết rằng khí quyển như nhau ở mọi giờ của các lượt đo. Bộ số liệu mẫu được mô phỏng với chính các giả thiết đó, nên nó không thể kiểm tra chúng; chỉ các lượt đo thật mới làm được.
- **Bức xạ mặt trời tới.** @eq:ebl-daily giữ độ xích vĩ và khoảng cách không đổi trong một ngày, và nó là thông lượng ở đỉnh khí quyển. Không khí và mây lấy đi một phần lớn trước khi ánh nắng tới mặt đất.

## Ứng dụng ngày nay

- **Vệ tinh.** Các kĩ sư thiết kế vệ tinh cân lượng ánh nắng nó nhận với lượng hồng ngoại nó phát ra, nhờ suất phản chiếu và hệ số phát xạ của lớp sơn, để giữ nó ở nhiệt độ an toàn.
- **Mái mát.** Một mái trắng gửi trở lại phần lớn ánh nắng, và căn phòng bên dưới mát hơn. Vì thế ở các xứ nóng, nhiều thành phố sơn trắng mái nhà.
- **Mô hình khí hậu.** Mọi mô hình khí hậu đều phải cho ra suất phản chiếu, lượng ánh nắng hấp thụ và lượng hồng ngoại đi ra như bản ghi CERES. Người xây dựng mô hình so sánh nó với bản ghi theo từng dải vĩ độ.
- **Nhiệt của đại dương.** Các phao lặn xuống và nổi lên ở mọi đại dương đo lượng nhiệt mà biển tích trữ mỗi năm. Tổng của chúng là thước đo tốt nhất cho sự mất cân bằng của Trái Đất, và CERES gắn bản ghi của mình với nó.
- **Hành tinh của các ngôi sao khác.** Các nhà thiên văn xếp hạng các hành tinh của những ngôi sao khác theo nhiệt độ cân bằng của chúng, tính từ công suất của ngôi sao, khoảng cách và một suất phản chiếu giả định (A1).

## Thảo luận

1. Một người bạn nói rằng Trái Đất ấm vì nó ở gần Mặt Trời. Hãy dùng suất phản chiếu và @eq:ebl-te để giải thích còn điều gì nữa quyết định nhiệt độ của nó.
2. Hãy thảo luận vì sao Trái Đất gần Mặt Trời nhất vào tháng 1, vậy mà tháng 1 lại là tháng lạnh nhất ở Hà Nội.
3. Băng tan và suất phản chiếu của một vùng giảm xuống. Hãy thảo luận xem điều này có thể làm vùng đó ấm hơn nữa như thế nào, và điều gì có thể chặn quá trình ấy lại.
4. Hãy thảo luận vì sao nhiệt độ trung bình của Mặt Trăng thấp hơn hẳn nhiệt độ phát xạ của nó, trong khi Trái Đất lại cao hơn nhiệt độ phát xạ của mình.
5. Sao Kim gần Mặt Trời hơn Trái Đất, vậy mà nhiệt độ phát xạ của nó lại thấp hơn. Hãy thảo luận xem điều này nói gì về câu "gần Mặt Trời thì nóng".
6. Trái Đất nhận thêm khoảng $\qty{1}{W/m^2}$, vậy mà không khí chỉ nóng thêm vài phần trăm của một kelvin mỗi năm. Hãy thảo luận xem phần năng lượng còn lại đi đâu, và vì sao đại dương làm chậm sự nóng lên của không khí.

Chỉ cho một người bạn: vào một ngày nắng, hãy đặt một tờ giấy trắng và một tờ giấy đen cạnh nhau dưới nắng trong mười phút. Sờ cả hai bằng mu bàn tay, rồi giải thích sự khác nhau bằng suất phản chiếu.

## Đi tiếp đến đâu

Chương 3 giải thích vì sao bề mặt Trái Đất, ở gần $\qty{288}{K}$ [@williams2024earth], ấm hơn nhiệt độ phát xạ $\qty{255}{K}$ của nó: không khí hấp thụ hồng ngoại của mặt đất và gửi một phần trở xuống. Chương 6 chuyển bức xạ mặt trời tới thành ánh nắng trên một tấm pin mặt trời, qua khí quyển và trên một mặt nghiêng. B6 lần theo cách khí quyển và đại dương mang phần dư của vùng nhiệt đới về phía hai cực.
