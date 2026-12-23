---
title: Ghi chú
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/notes.md
source_hash: "ee86206c"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Các đơn vị cho nhiệt của một người.** Năm 1941 Gagge, Burton và Bazett đề xuất một bộ đơn vị cho sự trao đổi nhiệt của một người với môi trường xung quanh [@gagge1941]. Đơn vị met của họ là $\qty{50}{kcal}$ cho mỗi giờ và mỗi mét vuông da, khoảng bằng công suất của một người ngồi nghỉ thoải mái. Đơn vị clo của họ là độ cách nhiệt của @sec:bdy-keeping-warm. MET của Compendium ngày nay tính cho mỗi kilôgam khối lượng cơ thể, không phải cho mỗi mét vuông da [@herrmann2024], nên hai đơn vị này không giống nhau.

**Quy tắc 3/4.** Trước năm 1932 nhiều nhà sinh lí học cho rằng tốc độ cơ bản của một con vật tuân theo diện tích bề mặt của nó. Kleiber đưa số liệu của 13 nhóm động vật, từ một con chim cu tới một con bò đực thiến, vào một bảng [@kleiber1932]. Tốc độ cho mỗi đơn vị $m^{3/4}$ thay đổi từ nhóm này sang nhóm khác ít hơn tốc độ cho mỗi mét vuông bề mặt. Đây là quy tắc của @eq:bdy-kleiber.

**Oxi như một dụng cụ đo công suất.** Năm 1949 Weir chỉ ra rằng năng lượng giải phóng trong cơ thể suy ra được từ thể tích oxi đã dùng và thể tích cacbon điôxit thải ra [@weir1949]. Công thức của ông có một số hạng nhỏ cho protein. Công thức của ông cho phép một mặt nạ trên mặt đo công suất chuyển hoá, như trong @sec:bdy-heart-and-breath.
:::

## Nguồn và tài liệu đọc thêm

- **Năng lượng thức ăn.** Các quy định của Liên minh châu Âu về nhãn thực phẩm cho các hệ số năng lượng và lượng tham chiếu của một ngày [@eu2011]. Các bảng thức ăn của Bộ Nông nghiệp Hoa Kỳ cho năng lượng và các chất dinh dưỡng của mỗi loại thức ăn, với các hệ số cho mỗi loại thức ăn [@usda2019sr].
- **Tốc độ chuyển hoá.** Mifflin và các đồng nghiệp cho công thức của tốc độ cơ bản và dải những người mà họ đã đo [@mifflin1990]. Bài báo về Compendium người lớn năm 2024 giải thích MET và cách các giá trị đã được đo [@herrmann2024], và trang web của nó liệt kê các giá trị của mọi hoạt động [@pacompendium2024]. Bài báo năm 1932 của Kleiber ngắn và cho toàn bộ số liệu của nó trong một bảng [@kleiber1932].
- **Hiệu suất và đi bộ.** Ettema và Lorås tổng quan hiệu suất của việc đạp xe và các cách định nghĩa nó [@ettema2009]. Kram, Domingo và Ferris mô tả thiết bị mô phỏng trọng lực thấp và các tốc độ chuyển từ đi bộ sang chạy [@kram1997].
- **Nhiệt của cơ thể.** De Dear và các đồng nghiệp đã đo các hệ số truyền nhiệt của mỗi phần của một hình nộm trong không khí lặng và trong gió [@dedear1997]. Steketee đã đo hệ số phát xạ của da [@steketee1973]. Bảng thuật ngữ của Uỷ ban Nhiệt của IUPS định nghĩa clo và met theo các đơn vị SI [@iups2001]. NIST Chemistry WebBook cho nhiệt hoá hơi riêng và áp suất hơi của nước ở mọi nhiệt độ [@lemmon2026]. Các cơ quan khí tượng của Canada và Hoa Kỳ cho công thức chỉ số gió lạnh [@eccc2023windchill; @nws2001windchill].
- **Tim và hơi thở.** Sách giáo khoa miễn phí về giải phẫu và sinh lí học của OpenStax cho nhịp tim, thể tích nhát bóp và huyết áp của một người lớn khi nghỉ [@betts2022]. Bài báo của Weir cho năng lượng của mỗi lít oxi với mỗi loại thức ăn [@weir1949].

## Giới hạn của mô hình

- **Các hệ số năng lượng.** @eq:bdy-food-energy dùng các hệ số trung bình cho mỗi nhóm chất dinh dưỡng. Với một loại thức ăn, kết quả có thể khác các bảng thức ăn vài phần trăm, như với quả chuối. @eq:bdy-climb cho độ cao lớn nhất, vì nó bỏ qua công suất dùng khi nghỉ trong lúc leo.
- **Tốc độ cơ bản.** @eq:bdy-mifflin là một phép khớp với người lớn khoẻ mạnh từ 19 tới 78 tuổi, với $R^2 = 0{,}71$. Với một người, nó đúng tới vài phần trăm, và với trẻ em hay người ốm nó có thể sai nhiều.
- **Các giá trị MET.** @eq:bdy-met dùng các giá trị trung bình trên người lớn từ 19 tới 59 tuổi trong một hoạt động đều. Với một người, công suất có thể khác vài chục phần trăm.
- **Quy tắc 3/4.** @eq:bdy-kleiber đúng với thú và chim khi nghỉ trong dải khối lượng của số liệu, với độ phân tán khoảng 8 phần trăm.
- **Hiệu suất.** Một giá trị của @eq:bdy-efficiency ít có ý nghĩa nếu nó không nói đó là hiệu suất gộp hay thuần. Bảng về đạp xe là cho một người đạp xe mô hình, từ các giá trị MET trung bình.
- **Bước đi con lắc.** @eq:bdy-walk-limit cần khối lượng ở hông, một chân cứng và một chân chỉ có thể đẩy. Sự chuyển sang chạy xảy ra ở một số Froude gần như cố định từ 1,0 tới 0,4 lần trọng lực của Trái Đất, nhưng không xa dưới mức đó.
- **Cân bằng nhiệt.** Bốn kiểu thời tiết dùng một nhiệt độ da, một người không mặc quần áo và các bức tường ở nhiệt độ của không khí. Hệ số $h_\mathrm{c}$ được đo trong nhà, trong gió tới $\qty{5.0}{m/s}$. @eq:bdy-radiation-linear cần một hiệu nhỏ giữa da và các bức tường. @eq:bdy-sweat chỉ đúng với mồ hôi bay hơi, và không khí phải có áp suất hơi thấp hơn áp suất hơi bão hoà ở da. @eq:bdy-clothes cần quần áo khô phủ toàn bộ da, một trạng thái dừng và không có gió xuyên qua vải.
- **Chỉ số gió lạnh.** @eq:bdy-wind-chill đúng với không khí ở hoặc dưới $\qty{0}{°C}$ và gió ít nhất $\qty{5}{km/h}$, và nó mô tả da trần của khuôn mặt.
- **Tim.** @eq:bdy-heart-power bỏ qua động năng của máu và coi áp suất của máu trở về tim bằng không. Vòng áp suất và thể tích là một mô hình.
- **Oxi.** @eq:bdy-oxygen-power với $\qty{20.3}{kJ/L}$ dùng $\mathrm{RQ} = 0{,}82$ và bỏ qua số hạng cho protein. Từ chất béo tới cacbohiđrat, năng lượng của một lít thay đổi 7 phần trăm.
- **Bài thực hành.** @eq:bdy-step-net lấy một đường thẳng của nhịp tim qua hai điểm, và việc bước lên bậc được dùng ở ngoài điểm trên. Bản ghi mẫu là mô phỏng, và các giá trị của nó không phải là phép đo trên một người thật.

## Ứng dụng ngày nay

- **Nhãn thực phẩm và chế độ ăn.** Nhãn thực phẩm ở nhiều nước in năng lượng tính từ các hệ số của @sec:bdy-food-energy. Các chuyên gia dinh dưỡng bắt đầu từ một công thức của tốc độ cơ bản và từ các giá trị MET để tìm năng lượng mà một người cần trong một ngày.
- **Đồng hồ và điện thoại.** Đồng hồ thể thao và ứng dụng điện thoại ước tính năng lượng của một buổi tập từ nhịp tim, tốc độ và khối lượng cơ thể. Chúng dùng một phép hiệu chuẩn kiểu như @lab:bdy-step-test, nên các con số của chúng đúng tới vài chục phần trăm.
- **Đo công suất của cơ thể.** Các bệnh viện và phòng thí nghiệm thể thao đo oxi và cacbon điôxit trong hơi thở bằng một mặt nạ hay một chụp đầu. Họ tìm công suất chuyển hoá bằng công thức của Weir.
- **Quần áo và nhà cửa.** Các nhà sản xuất quần áo dã ngoại thử chúng trên các hình nộm được làm nóng và cho độ cách nhiệt của chúng theo clo. Các kĩ sư thiết kế hệ thống sưởi và làm mát cho các toà nhà dùng met và clo để đặt mức dễ chịu cho những người ở bên trong.
- **Cảnh báo thời tiết.** Các cơ quan khí tượng công bố chỉ số gió lạnh vào mùa đông và các cảnh báo nóng ẩm vào mùa hè, khi mồ hôi không thể làm mát cơ thể.

## Thảo luận

1. Một người bạn nói rằng một người muốn giảm khối lượng nên tập luyện và không cần để ý tới thức ăn. Hãy dùng các con số của @ex:bdy-run-met và @sec:bdy-food-energy để thảo luận điều này.
2. Vì sao một con vật lớn, như một con voi, cần ít thức ăn cho mỗi kilôgam khối lượng của nó hơn một con chuột? Quy tắc 3/4 là một định luật vật lí hay một phép khớp với số liệu?
3. Một cái quạt không làm mát không khí của căn phòng. Vì sao một người ngồi trước nó cảm thấy mát hơn? Khi nào một cái quạt thôi có ích, theo @fig:bdy-heat-balance?
4. Một chiếc đồng hồ thể thao hiện "500 kcal" sau một lần chạy. Đồng hồ đã đo gì, và nó đã tính gì? Bạn tin con số đó tới mức nào?

Chỉ cho một người bạn: nhúng một bàn tay vào một bát nước ở nhiệt độ phòng và giữ bàn tay kia khô, rồi vẫy cả hai trong không khí. Hãy hỏi bạn của bạn bàn tay nào sẽ thấy lạnh hơn, và vì sao, trước khi bạn giải thích bằng @eq:bdy-sweat.

## Đi tiếp đến đâu

Cơ thể như một động cơ còn trở lại trong phần còn lại của tập này. Chương 5 tìm công suất để đạp một chiếc xe đạp chống lại lực cản lăn và lực cản không khí; với hiệu suất của @sec:bdy-efficiency nó cho công suất thức ăn của một chuyến đi. Chương 6 dùng dòng nhiệt qua một bề mặt với một hệ số truyền nhiệt, như trong @eq:bdy-convection, để tìm thức ăn chín nhanh tới mức nào. Chương 7 giải thích nhiệt hoá hơi riêng và áp suất hơi bão hoà của nước, hai con số quyết định mồ hôi làm mát như thế nào. Chương 11 định nghĩa độ ẩm tương đối và điểm sương, và chỉ số nhiệt của nó cho biết cái nóng ẩm cảm thấy như thế nào, như trong trường hợp (d) của @fig:bdy-heat-balance. Tập F1 trở lại với quy tắc 3/4 và với sự thay đổi theo kích thước của các con vật.
