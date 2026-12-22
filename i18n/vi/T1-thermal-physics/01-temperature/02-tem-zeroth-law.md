---
title: Nguyên lí thứ không và nhiệt độ
source: content/T1-thermal-physics/01-temperature/02-tem-zeroth-law.md
source_hash: "bf935325"
translator: agent
reviewed_by: ""
---

@sec:tem-equilibrium đã đưa ra một phép thử cho hai vật: cho chúng tiếp xúc qua một thành truyền nhiệt và xem trạng thái của chúng có thay đổi không. Phép thử so sánh mỗi lần hai vật. Một nhiệt kế cần nhiều hơn thế. Nó phải so sánh hai vật không bao giờ chạm nhau, như nước của một bể hôm nay và nước của một bể năm ngoái. Mục này cho thấy điều gì làm cho phép so sánh như vậy thực hiện được.

## Ba vật

::: experiment xp:tem-three-bodies (Hai vật cân bằng với một vật thứ ba)
Lấy ba vật: một cốc nước A, một khối đồng B và một bầu khí nhỏ C có đồng hồ đo, bầu khí này sẽ là nhiệt kế. Cho C tiếp xúc với A qua một thành truyền nhiệt và chờ đến khi đồng hồ đo đứng yên. Bây giờ C cân bằng với A. Lấy C ra, có một thành đoạn nhiệt bao quanh để số đọc của nó giữ nguyên, và cho nó tiếp xúc với B. Giả sử đồng hồ đo không nhúc nhích: C cũng cân bằng với B. Bây giờ cho A và B tiếp xúc với nhau qua một thành truyền nhiệt. Kết quả, trong mọi phép thử loại này với các vật bất kì, là A và B không thay đổi: chúng cân bằng với nhau [@blundell2010, Chapter 4] [@schroeder2000, Section 1.1]. @fig:tem-zeroth cho thấy ba bước.
:::

::: figure fig:tem-zeroth {fig=t1-01-zeroth width=1}
Nguyên lí thứ không trong ba bước. (a) Nhiệt kế C đạt cân bằng với vật A, và đồng hồ đo của nó ổn định. (b) C, với cùng số đọc đó, chạm vào vật B, và đồng hồ đo không nhúc nhích. (c) A và B chạm nhau, và không vật nào thay đổi.
:::

Kết quả này là một sự thật của kinh nghiệm, không phải một quy tắc của lôgic. Không có gì trong ý niệm cân bằng buộc nó phải đúng. Nó đã được dùng hai thế kỉ trước khi có người viết nó ra thành một định luật, và khi nó được viết ra, nguyên lí thứ nhất và nguyên lí thứ hai của nhiệt động lực học đã có số thứ tự của chúng. Fowler đặt cho nó tên nguyên lí thứ không vào những năm 1930, vì về lôgic nó đứng trước hai nguyên lí kia [@fowler1939].

::: law law:tem-zeroth (Nguyên lí thứ không của nhiệt động lực học) {evidence=xp:tem-three-bodies}
**Nguyên lí thứ không** của nhiệt động lực học: nếu hai vật cùng cân bằng nhiệt với một vật thứ ba, thì chúng cân bằng nhiệt với nhau.
:::

## Một quan hệ không nhất thiết phải đúng

Để thấy rằng nguyên lí thứ không có nói lên một điều gì đó, hãy so sánh nó với một quan hệ mà cùng bước đó không đúng. Gọi hai vật là "hút nhau" khi chúng kéo nhau bằng một lực từ. Một nam châm hút một cái đinh sắt, và nó hút một cái đinh sắt thứ hai. Hai cái đinh, khi ở xa nam châm, không hút nhau. "Cùng bị hút về một vật thứ ba" không dẫn đến "hút nhau". Quan hệ hút nhau không có tính bắc cầu: bước đi từ "A với C" và "B với C" đến "A với B" không đúng.

Cân bằng thì khác, và chỉ thí nghiệm mới cho biết điều đó. Nguyên lí thứ không nói rằng cân bằng nhiệt có tính bắc cầu. Nó cũng có tính đối xứng, vì nếu A không làm thay đổi B thì B không làm thay đổi A, và mỗi vật cân bằng với chính nó. Một quan hệ có ba tính chất này là một quan hệ tương đương (math3:A1). Nó chia mọi trạng thái của mọi vật thành các lớp: hai trạng thái thuộc một lớp khi chúng cân bằng với nhau, và thuộc hai lớp khác nhau khi chúng không cân bằng với nhau. Mỗi trạng thái thuộc một lớp và chỉ một lớp.

## Nhiệt độ là nhãn của một lớp

Các lớp là cái mà một nhiệt kế đo. Chọn một vật C làm nhiệt kế, với một đồng hồ đo có một số đọc cho mỗi lớp. C tiếp xúc với một vật thì đi vào lớp của vật đó, và khi đó số đọc của nó gọi tên lớp. Hai vật cho C cùng một số đọc thì thuộc một lớp, nên theo nguyên lí thứ không chúng cân bằng với nhau, dù chúng chưa bao giờ chạm nhau. Đó là phép so sánh mà phần đầu mục này đòi hỏi.

::: definition def:tem-temperature (Nhiệt độ)
**Nhiệt độ** của một vật ở trạng thái cân bằng nhiệt là một con số gắn nhãn cho lớp của nó: hai vật có cùng nhiệt độ khi chúng cân bằng nhiệt với nhau, và có nhiệt độ khác nhau khi chúng không cân bằng nhiệt với nhau.
:::

Định nghĩa này làm cho nhiệt độ thành một tính chất của trạng thái của một vật, mà một nhiệt kế đọc được mà không làm nó thay đổi nhiều, miễn là nhiệt kế nhỏ. Nó chưa nói con số nào đi với lớp nào, hay lớp nào trong hai lớp nóng hơn. Quy tắc nào cho mỗi lớp một con số khác nhau cũng dùng được. @sec:tem-thermometers cho thấy quy tắc đến từ một nhiệt kế và một lựa chọn, và các nhiệt kế khác nhau cho các quy tắc khác nhau. @sec:tem-gas-thermometer tìm một quy tắc không phụ thuộc vào nhiệt kế.

## Đường đẳng nhiệt

Một lớp trạng thái có thể vẽ ra được. Với một lượng khí cố định, trạng thái được xác định bởi hai số, áp suất $p$ và thể tích $V$. Cho khí tiếp xúc với một bể nước lớn có số đọc nhiệt kế cố định, và thay đổi thể tích của nó thật chậm bằng một pit-tông. Mỗi trạng thái mà khí đi qua đều cân bằng với bể, nên tất cả chúng thuộc một lớp. Vẽ trên đồ thị của $p$ theo $V$, các trạng thái này tạo thành một đường cong, một đường đẳng nhiệt. Với không khí ở gần điều kiện phòng, tích $pV$ gần như không đổi dọc theo một đường đẳng nhiệt, nên các đường cong gần với các hypebol, như Boyle tìm ra năm 1662. Chương 2 bàn về định luật này.

Vật nào có hai biến số cũng có các đường đẳng nhiệt riêng. Một sợi dây cao su có một chiều dài và một lực căng. Treo một sợi dây cao su trong cùng bể đó, và đo lực căng cần để giữ nó ở mỗi chiều dài. Các cặp lực căng và chiều dài tạo thành đường đẳng nhiệt của sợi dây. @fig:tem-isotherms cho thấy các đường đẳng nhiệt của một chất khí và của một sợi dây cao su cạnh nhau, mỗi đường được gắn nhãn bằng số đọc của một nhiệt kế. Theo nguyên lí thứ không, khí trên đường đẳng nhiệt có số đọc 40 và sợi dây trên đường đẳng nhiệt có số đọc 40 của nó cân bằng với nhau, ở mọi trạng thái của mỗi vật. Các đường cong của chúng không có gì khác chung.

::: figure fig:tem-isotherms {fig=t1-01-isotherms width=1 interactive=tem-isotherms}
Các đường đẳng nhiệt của hai vật, được gắn nhãn bằng số đọc của một nhiệt kế. (a) Một chất khí: áp suất theo thể tích, với các số đọc 0, 20, 40, 60 và 80. (b) Một sợi dây cao su: lực căng theo chiều dài chia cho chiều dài khi không tải, với cùng các số đọc đó. Một trạng thái trên đường 40 của (a) cân bằng với một trạng thái trên đường 40 của (b). Sợi dây cao su theo một mô hình đơn giản của lực căng trong cao su, các đường cong không phải là số đo.
:::

Sợi dây cao su cho thấy một điều bất ngờ mà Chương 11 giải thích. Ở một chiều dài cố định, sợi dây kéo mạnh hơn ở nhiệt độ cao hơn: các đường đẳng nhiệt của nó dịch lên khi số đọc tăng. Một sợi dây thép làm điều ngược lại. Các đường đẳng nhiệt của mỗi vật có hình dạng riêng, và nguyên lí thứ không chỉ gắn chúng với nhau qua các nhãn.

::: check chk:tem-zeroth-law
1. Hai cốc trà, mỗi cốc cho một nhiệt kế số đọc 61,0. Chúng chưa bao giờ chạm nhau. Nguyên lí thứ không cho bạn biết gì về chúng?
2. Hãy nêu một quan hệ giữa người với người có tính đối xứng nhưng không có tính bắc cầu.
3. Vì sao một nhiệt kế phải nhỏ so với vật mà nó đọc nhiệt độ?
4. Hai đường đẳng nhiệt của một chất khí cắt nhau tại một điểm. Vì sao điều đó không thể xảy ra?
:::
