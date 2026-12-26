---
title: "Thí nghiệm: một palăng theo công ảo"
source: content/M3-analytical-mechanics/01-constraints/08-cns-pulley-lab.md
source_hash: "680ac7a9"
translator: agent:m1ch12
reviewed_by: ""
---

@ex:cns-pulley-block đã tìm lực kéo lên một palăng từ một dịch chuyển ảo: $F = mg/n$ với $n$ nhánh dây. Nó coi các ròng rọc là nhẵn, để sợi dây là một liên kết lí tưởng. Các ròng rọc thật quay trên các trục có ma sát, và sợi dây uốn quanh chúng. Trong thí nghiệm này, bạn nâng một chai nước bằng một, hai và bốn nhánh dây, đọc lực kéo trên một cân hành lí và đo xem tay bạn và cái chai đi được bao xa. Sau đó bạn thấy một palăng thật gần với trường hợp lí tưởng đến đâu, và cách đọc ra trường hợp lí tưởng từ nó. @fig:cns-lab-setup cho thấy cách bố trí.

::: figure fig:cns-lab-setup {fig=m3-01-lab-setup width=1}
Cách bố trí với $n = 1$, 2 và 4 nhánh dây. Ròng rọc trên treo vào một cái móc, và sợi dây chạy từ nó đến một cân hành lí trong tay bạn. Cái chai treo vào ròng rọc dưới, hoặc vào sợi dây khi $n = 1$. Một thước dây đặt cạnh sợi dây cho các quãng đường mà tay và cái chai đi được.
:::

## Vì sao đi lên và đi xuống

Khi bạn nâng, ma sát trong mỗi ròng rọc chống lại chuyển động, và bạn phải kéo mạnh hơn $mg/n$. Khi bạn hạ cái chai xuống từ từ, ma sát lại chống lại chuyển động, và bây giờ nó giúp bạn giữ cái chai. Vì vậy lực kéo lớn hơn giá trị lí tưởng khi đi lên và nhỏ hơn khi đi xuống. Nếu ma sát như nhau theo cả hai chiều, trung bình của hai lực kéo gần bằng $mg/n$. Với một tốc độ chậm và đều, cái chai hầu như không có gia tốc, nên mỗi số đọc là một sự cân bằng, trường hợp của @eq:cns-virtual-work.

::: lab lab:cns-pulley-block (Một palăng theo công ảo) {kind=home kit=extras}
*Mục tiêu.* Đo lực kéo nâng lên và hạ xuống một cái chai với một, hai và bốn nhánh dây, và các quãng đường mà tay và cái chai đi được. So sánh lực kéo trung bình với $mg/n$, và tỉ số của các quãng đường với $n$.

*Dụng cụ.* Một cân hành lí đọc tới \qty{10}{g}. Hai ròng rọc đôi nhỏ, loại bán cho rèm cửa hay dây phơi quần áo. Khoảng \qty{4}{m} dây trơn. Một chai \qty{1.5}{L} đổ đầy nước, đựng trong một túi có quai. Một thước dây và một mẩu băng dính. Một cái móc chắc hay một thanh ngang phía trên khung cửa, cao khoảng \qty{2}{m} so với sàn. Một tấm lót mềm hay một cái gối.

*Các bước.*

1. Cân cái chai trong túi của nó bằng cân hành lí, giữ yên. Gọi số đọc là $m$.
2. Với $n = 1$, treo một ròng rọc vào móc. Buộc túi vào sợi dây, vắt sợi dây qua ròng rọc và móc cân vào đầu tự do. Đặt cái chai nằm trên tấm lót.
3. Kéo xuống từ từ và đều, để cái chai đi lên với tốc độ không đổi. Đọc cân trong lúc cái chai chuyển động. Lặp lại ba lần và lấy trung bình.
4. Hạ cái chai xuống theo cùng cách, và đọc cân trong lúc nó đi xuống. Lặp lại ba lần.
5. Đánh dấu sợi dây tại chỗ cân bằng băng dính. Kéo dấu xuống \qty{40}{cm}, và đo xem cái chai đi lên bao nhiêu.
6. Với $n = 2$, treo túi vào ròng rọc thứ hai. Buộc sợi dây vào ròng rọc trên, dẫn nó xuống vòng quanh ròng rọc dưới, lên qua ròng rọc trên và xuống đến cân. Lặp lại các bước 3 đến 5.
7. Với $n = 4$, dẫn sợi dây vòng quanh cả hai bánh của mỗi ròng rọc, để bốn nhánh dây giữ ròng rọc dưới. Lặp lại các bước 3 đến 5.

::: safety
Hãy kiểm tra rằng cái móc chịu được hơn hai lần trọng lượng của cái chai trước lần chạy đầu tiên. Giữ cái chai ở trên tấm lót và không bao giờ cao quá \qty{0.5}{m} so với nó. Giữ chân và mặt của bạn tránh xa phía dưới nó. Buộc sợi dây bằng những nút chắc, và kiểm tra chúng trước mỗi lần chạy.
:::
:::

## Các số đọc

*Số đọc mô phỏng.* Các số trong bảng là số đọc mô phỏng, không phải đo thật. Chúng được lấy từ một mô hình trong đó mỗi ròng rọc truyền đi 95 phần trăm lực căng khi sợi dây chuyển động, làm tròn đến \qty{10}{g} của cân. Hãy tự làm một lần chạy và dùng số đọc của chính bạn.

Cái chai trong túi của nó có $m = \qty{1.55}{kg}$. Cân chỉ lực kéo dưới dạng một khối lượng, nên số đọc lí tưởng là $m/n$.

| $n$ | lên (kg) | xuống (kg) | trung bình (kg) | lí tưởng $m/n$ (kg) | chai đi lên (cm) |
| --- | --- | --- | --- | --- | --- |
| 1 | 1,63 | 1,47 | 1,55 | 1,55 | 40 |
| 2 | 0,84 | 0,72 | 0,78 | 0,775 | 20 |
| 4 | 0,44 | 0,34 | 0,39 | 0,3875 | 10 |

Với một lần kéo \qty{40}{cm}, cái chai đi lên 40, 20 và \qty{10}{cm}, nên nó đi lên $1/n$ quãng đường của tay. Đó là dịch chuyển ảo của @ex:cns-pulley-block, bây giờ là thực. Lực kéo trung bình khớp với $m/n$ trong phạm vi \qty{10}{g}, độ phân giải của cân. @fig:cns-lab-readings vẽ các số đọc.

::: figure fig:cns-lab-readings {fig=m3-01-lab-readings width=0.75}
Số đọc mô phỏng, không phải đo thật. Số đọc của cân theo số nhánh dây, khi nâng lên (lên) và khi hạ xuống (xuống), với giá trị lí tưởng $m/n$ là một đường cong. Trung bình của hai số đọc nằm trên đường cong. Khoảng cách giữa chúng, tính theo phần của giá trị lí tưởng, tăng theo số nhánh dây.
:::

## Một mô hình của ma sát

Một mô hình đơn giản cho biết độ lớn của ma sát. Giả sử mỗi ròng rọc truyền đi phần $\eta$ của lực căng khi sợi dây chuyển động qua nó. Khi đi lên, lực căng giảm đi theo thừa số $\eta$ tại mỗi ròng rọc từ tay đến đầu cố định, và $n$ nhánh dây giữ cái chai mang $\eta F, \eta^2 F, \ldots, \eta^n F$. Khi đi xuống, thay vào đó nó tăng theo thừa số $1/\eta$. Sự cân bằng của khối dưới cho

$$
F_\uparrow = \frac{mg}{\eta + \eta^2 + \cdots + \eta^n} , \qquad F_\downarrow = \frac{mg}{\eta^{-1} + \eta^{-2} + \cdots + \eta^{-n}} .
$$ {#eq:cns-block-pull}

Với $\eta = 1$, cả hai đều bằng $mg/n$. [Hiệu suất]{.idx} của palăng khi đi lên là công thực hiện lên cái chai chia cho công của tay, $(mg\,\delta s/n)/(F_\uparrow\,\delta s)$. Với $n = 4$, các số đọc cho $0{,}3875/0{,}44 = 0{,}88$. Tay sinh công \qty{1.73}{J} trong một lần kéo \qty{40}{cm}, và cái chai nhận được \qty{1.52}{J}; phần còn lại làm nóng các trục.

Các lực ma sát của các trục không phải là liên kết lí tưởng. Công ảo của chúng khác không, nên chúng đi vào @eq:cns-virtual-work như các lực hoạt động, và @eq:cns-block-pull là kết quả. Trung bình của hai lực kéo loại bỏ chúng, đến bậc nhất theo $1 - \eta$.

## Độ bất định

Cân đọc tới \qty{10}{g}, và số đọc rung khi sợi dây chuyển động, khoảng \qty{20}{g} với một cân rẻ tiền. Trung bình của ba lần chạy giảm con số này xuống khoảng \qty{10}{g}. Với $n = 4$, đó là 3 phần trăm của lực kéo, nên phép thử bốn nhánh dây là khó nhất. Tốc độ cũng quan trọng. Một cú giật làm cái chai có gia tốc và cộng thêm $ma/n$ vào số đọc, nên hãy kéo chậm và đều hết mức có thể. Các quãng đường chính xác đến khoảng \qty{0.5}{cm} trên \qty{40}{cm}.

::: check chk:cns-lab
1. Với $n = 4$, cân chỉ \qty{0.44}{kg} khi đi lên và \qty{0.34}{kg} khi đi xuống. Vì sao trung bình là một ước lượng của $m/n$ tốt hơn mỗi số đọc?
2. Với $n = 2$, hãy tìm $\eta$ từ số đọc khi đi lên bằng @eq:cns-block-pull.
3. Một người bạn hạ cái chai xuống nhanh và đọc được \qty{0.30}{kg} với $n = 4$. Điều gì đã sai?
:::
