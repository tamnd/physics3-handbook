---
title: Trục quay chuyển động
source: content/A1-astronomy/01-the-sky-from-your-window/05-sky-moving-axis.md
source_hash: "981df625"
translator: agent:m1ch12
reviewed_by: ""
---

Liệu Polaris có mãi chỉ hướng bắc? Cho đến giờ, trục của Trái Đất vẫn cố định: nó chỉ về Polaris, và bầu trời quay quanh nó. Trong một đời người, điều này gần đúng, nhưng qua nhiều thế kỉ thì không. Trục quay chậm trên một mặt nón, và các thiên cực di chuyển giữa các ngôi sao. Chúng ta theo dõi chuyển động đó, từ lúc nó được phát hiện đến các sao cực của quá khứ xa xưa và của tương lai.

## Hipparchus và Spica

Vào khoảng năm 130 trước Công nguyên (TCN), nhà thiên văn Hy Lạp Hipparchus đo vị trí của ngôi sao sáng Spica. Ông thấy nó ở khoảng $\qty{6}{°}$ về phía tây của điểm thu phân, điểm mà Mặt Trời đi qua xích đạo trời xuống phía nam. Timocharis ở Alexandria đã đo cùng ngôi sao này khoảng 150 năm trước đó, và thấy nó ở $\qty{8}{°}$ về phía tây của điểm phân [@ptolemy1998]. Các ngôi sao khác cũng dịch chuyển như vậy. Vậy các ngôi sao không xích lại gần nhau: toàn bộ khung của các điểm phân đã trượt dọc theo hoàng đạo, @fig:sky-hipparchus. Hipparchus thấy rằng độ dịch chuyển ít nhất là $\qty{1}{°}$ mỗi thế kỉ.

::: figure fig:sky-hipparchus {fig=a1-01-hipparchus width=0.9}
Spica và điểm thu phân A trên hoàng đạo, vào thời Timocharis (khoảng năm 280 TCN, hình trên) và thời Hipparchus (khoảng năm 130 TCN, hình dưới). Spica vẫn ở chỗ của nó giữa các ngôi sao. Điểm phân dịch về phía tây dọc theo hoàng đạo khoảng $\qty{2}{°}$ trong 150 năm giữa hai thời điểm, nên khoảng cách từ Spica đến điểm phân giảm từ khoảng $\qty{8}{°}$ xuống khoảng $\qty{6}{°}$.
:::

Sự trượt chậm về phía tây của các điểm phân dọc theo hoàng đạo là **tuế sai**. Ngày nay nó được đo rất chính xác: các điểm phân dịch chuyển $\qty{50.288}{″}$ mỗi năm [@capitaine2003].

::: example ex:sky-hipparchus-shift (Độ dịch chuyển mà Hipparchus thấy)
Với tốc độ $\qty{50.288}{″}$ mỗi năm, độ dịch chuyển trong 150 năm từ Timocharis đến Hipparchus là
$$ 150 \times \qty{50.288}{″} = \qty{7543}{″} = \qty{2.10}{°} . $$
Kết quả này khớp với $\qty{2}{°}$ từ hai phép đo của họ. Như vậy là $\qty{1.40}{°}$ mỗi thế kỉ, nên con số "ít nhất $\qty{1}{°}$" của Hipparchus là một cận dưới an toàn.
:::

## Trái Đất là một con quay

Điều gì làm các điểm phân trượt đi? Newton tìm ra nguyên nhân, 1800 năm sau. Trái Đất tự quay, và sự tự quay làm nó phình ra ở xích đạo. Mặt Trời và Mặt Trăng kéo phần phình đó và tìm cách đưa nó vào mặt phẳng quỹ đạo. Nhưng mômen lực vuông góc với mômen động lượng của sự tự quay, nên trục không dựng đứng lên. Thay vào đó, nó quay trên một mặt nón, như trục của một bánh xe đang quay, @fig:sky-top. Tập M1 bàn về điều này ở @sec:precession, nơi nó tìm mômen lực từ tốc độ quan sát được, và @fig:earth-precession vẽ mặt nón.

::: figure fig:sky-top {fig=a1-01-top width=0.8}
Trái Đất như một con quay, không theo tỉ lệ. Phần phình ở xích đạo được tô đậm. Lực kéo của Mặt Trời lên phía gần của phần phình lớn hơn lên phía xa, và điều đó tạo ra một mômen lực $\boldsymbol{\tau}$ hướng vào trong trang giấy. Mômen lực làm mômen động lượng $\mathbf{L}$ của sự tự quay quay trên một mặt nón có nửa góc ở đỉnh $\qty{23.44}{°}$ quanh pháp tuyến của quỹ đạo, ngược chiều với sự tự quay.
:::

Trục giữ nguyên độ nghiêng so với mặt phẳng quỹ đạo, $\varepsilon = \qty{23.44}{°}$, và quay quanh pháp tuyến của mặt phẳng đó, @fig:sky-top. Trên bầu trời, pháp tuyến chỉ về cực bắc của hoàng đạo, trong chòm Thiên Long (Draco). Vậy thiên cực bắc vẽ một đường tròn bán kính $\qty{23.44}{°}$ quanh cực hoàng đạo. Xích đạo trời vuông góc với trục, nên nó quay theo trục, và các giao điểm của nó với hoàng đạo, tức các điểm phân, trượt dọc theo hoàng đạo.

::: example ex:sky-precession-period (Chu kì của tuế sai)
Một vòng đầy đủ $\qty{360}{°} = \qty{1296000}{″}$ với tốc độ $\qty{50.288}{″}$ mỗi năm mất
$$ T = \frac{\qty{1296000}{″}}{\qty{50.288}{″/yr}} = \qty{25772}{yr} , $$
tức khoảng 25 800 năm. Trong 72 năm, khoảng một đời người, điểm phân dịch chuyển $\qty{1.0}{°}$, bằng hai lần đường kính của Mặt Trăng tròn. Từ các danh mục sao của người Hy Lạp, khoảng 2150 năm trước, nó đã dịch chuyển $\qty{30}{°}$, tức một cung hoàng đạo.
:::

Lực kéo của các hành tinh cũng làm chính mặt phẳng quỹ đạo quay một chút, và độ nghiêng $\varepsilon$ dao động giữa khoảng $\qty{22.1}{°}$ và $\qty{24.5}{°}$ trong 41 000 năm. Những hiệu ứng này làm đường tròn của thiên cực thay đổi khoảng một độ trong mười nghìn năm tới, nên trong chương này chúng ta bỏ qua chúng.

## Các sao cực của quá khứ và tương lai

Thiên cực đã ở đâu, và sẽ đi về đâu? @fig:sky-pole-path cho thấy đường tròn mà thiên cực bắc vẽ giữa các ngôi sao. Ngày nay thiên cực ở gần Polaris, và nó vẫn đang tiến lại gần hơn. Nó đi qua gần Polaris nhất vào khoảng năm 2100, ở khoảng cách $\qty{0.46}{°}$, @fig:sky-polaris-distance, rồi sau đó rời xa.

::: figure fig:sky-pole-path {fig=a1-01-pole-path width=1 interactive=sky-precession}
Đường đi của thiên cực bắc giữa các ngôi sao trong một vòng tuế sai, một đường tròn bán kính $\qty{23.44}{°}$ quanh cực hoàng đạo (dấu chữ thập), với các mốc thời gian đánh dấu mỗi 2000 năm. Thiên cực đi qua gần Thuban trong chòm Thiên Long vào khoảng năm 2800 TCN, gần Polaris vào khoảng năm 2100 và gần Vega vào khoảng năm 14 000. Các ngôi sao được vẽ bằng chấm có diện tích tăng theo độ sáng. Đường tròn bỏ qua sự thay đổi chậm của độ nghiêng, nên các mốc thời gian và các khoảng cách chỉ đúng đến khoảng một độ.
:::

::: figure fig:sky-polaris-distance {fig=a1-01-polaris-distance width=0.9}
Góc giữa Polaris và thiên cực bắc từ năm 1000 đến năm 3000, theo công thức tuế sai của Meeus [@meeus1998]. Góc này là $\qty{6.2}{°}$ vào năm 1000 và $\qty{0.62}{°}$ vào năm 2027. Nó nhỏ nhất, $\qty{0.46}{°}$, vào khoảng năm 2100, rồi lại tăng lên $\qty{2.3}{°}$ vào năm 2500 và $\qty{5.0}{°}$ vào năm 3000.
:::

Thiên cực không phải lúc nào cũng ở gần một ngôi sao sáng. Khi các kim tự tháp Giza được xây, vào khoảng năm 2600 TCN, thiên cực ở gần ngôi sao mờ Thuban trong chòm Thiên Long. Thuban cách thiên cực chưa đến nửa độ vào khoảng năm 2800 TCN. Khoảng 12 000 năm nữa, thiên cực sẽ cách Vega, ngôi sao sáng thứ năm của bầu trời đêm, trong phạm vi khoảng $\qty{5}{°}$. Trong những quãng dài của vòng tuế sai, không có ngôi sao sáng nào ở gần thiên cực bắc. Thiên cực nam ngày nay hoàn toàn không có ngôi sao sáng nào ở gần. Ngôi sao gần nhất mà mắt thường thấy được là Polaris Australis, $\sigma$ Octantis, cấp sao 5,5, cách thiên cực khoảng $\qty{1.2}{°}$.

## Tọa độ kèm theo một ngày

Tuế sai gây phiền cho mọi danh mục sao. Điểm phân V là gốc của xích kinh, và xích đạo trời là gốc của xích vĩ. Cả hai đều chuyển động theo tuế sai, nên xích kinh và xích vĩ của mọi ngôi sao thay đổi chậm. Vì thế một danh mục sao phải nói hệ tọa độ của nó đúng cho ngày nào, tức kỉ nguyên của danh mục. Các danh mục ngày nay dùng hệ tọa độ của kỉ nguyên J2000, giữa trưa ngày 1 tháng 1 năm 2000; một danh mục năm 1950 dùng B1950. Để tìm vị trí của một ngôi sao đêm nay, một chương trình chuyển vị trí của nó từ kỉ nguyên đến ngày quan sát, như `skychart` làm.

::: example ex:sky-polaris-drift (Sự trôi của Polaris)
Tuế sai làm xích vĩ của một ngôi sao thay đổi khoảng $n\cos\alpha$ mỗi năm, trong đó $n = \qty{20.04}{″}$ mỗi năm là phần của tuế sai theo các kinh tuyến. Polaris ở $\alpha = \qty{37.95}{°}$ và $\delta = \qty{89.264}{°}$ theo J2000. Xích vĩ của nó tăng $\qty{20.04}{″} \times \cos\qty{37.95}{°} = \qty{15.8}{″}$ mỗi năm. Trong 27 năm từ 2000 đến 2027,
$$ \delta = \qty{89.264}{°} + \frac{27 \times \qty{15.8}{″}}{\qty{3600}{″/°}} = \qty{89.264}{°} + \qty{0.119}{°} = \qty{89.383}{°} . $$
`skychart` cho $\qty{89.380}{°}$ vào ngày 1 tháng 1 năm 2027. Chênh lệch nhỏ này đến từ công thức tốc độ gần đúng và từ quang sai ánh sáng, hiệu ứng làm mọi ngôi sao dịch chuyển đến $\qty{20}{″}$ trong năm. Một bản đồ sao J2000 đặt Polaris xa thiên cực hơn $\qty{0.12}{°}$ so với vị trí đêm nay, bằng một phần tư đường kính của Mặt Trăng.
:::

Tuế sai cũng tạo ra hai loại năm. Lịch đi theo các mùa, nên nó đếm năm chí tuyến, từ một điểm xuân phân đến điểm xuân phân kế tiếp: $\qty{365.2422}{d}$. Trái Đất đi một vòng quanh Mặt Trời so với các ngôi sao trong một năm sao, $\qty{365.2564}{d}$. Điểm phân dịch về phía tây để gặp Mặt Trời, nên năm chí tuyến ngắn hơn một khoảng bằng thời gian Mặt Trời cần để đi hết $\qty{50.288}{″}$, khoảng 20 phút.

Tuế sai là lí do các cung hoàng đạo không còn khớp với các chòm sao. Các cung bắt đầu tại điểm xuân phân, như khi người Hy Lạp vạch ra chúng. Khi đó điểm xuân phân ở trong chòm Bạch Dương (Aries), nhưng từ đó đến nay nó đã dịch $\qty{30}{°}$ về phía tây vào chòm Song Ngư (Pisces), và nó sẽ đến ranh giới của chòm Bảo Bình (Aquarius) vào khoảng năm 2600. Các mùa vẫn ở nguyên tháng của chúng, vì lịch đi theo các điểm phân. Chính các ngôi sao của mỗi mùa mới thay đổi: sau 13 000 năm, các ngôi sao của những đêm tháng 12 sẽ lên cao trong những đêm tháng 6.

::: check chk:sky-moving-axis
1. Sao cực bắc năm 2027 là ngôi sao nào, và thiên cực đang tiến lại gần hay rời xa nó?
2. Xích kinh của một ngôi sao trên xích đạo trời, gần điểm phân V, thay đổi bao nhiêu trong 100 năm?
3. Sau 13 000 năm, vào ngày hạ chí Mặt Trời sẽ ở trong chòm Kim Ngưu (Taurus), như hiện nay, hay ở gần phía đối diện của hoàng đạo?
:::
