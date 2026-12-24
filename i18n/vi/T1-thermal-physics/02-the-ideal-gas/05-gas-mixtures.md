---
title: Hỗn hợp khí và khí thực
source: content/T1-thermal-physics/02-the-ideal-gas/05-gas-mixtures.md
source_hash: "0078a5fb"
translator: agent
reviewed_by: ""
---

Mỗi hơi thở của bạn là một hỗn hợp: nitơ, ôxi, argon, cacbon điôxit và hơi nước. Phổi chỉ cần ôxi, còn lại thì không. Vậy trong áp suất của không khí, phần nào thuộc về ôxi? Mục này trả lời câu hỏi đó trước. Sau đó nó hỏi khí thực lệch khỏi định luật khí lí tưởng bao xa khi ta nén nó.

## Định luật Dalton

Trong khí lí tưởng, giữa hai lần va chạm các phân tử không tác dụng gì lên nhau. Nên phân tử ôxi trong không khí đập vào thành bình như thể chẳng có nitơ nào ở đó. Vì thế mỗi khí trong hỗn hợp đẩy lên thành bình y như khi một mình nó chiếm đầy bình.

::: definition def:gas-partial (Áp suất riêng phần)
Cho riêng một khí của hỗn hợp chiếm toàn bộ thể tích của hỗn hợp, ở cùng nhiệt độ. Áp suất mà khí ấy có khi đó gọi là **áp suất riêng phần** $p_i$.
:::

Năm 1801, John Dalton thấy rằng áp suất của hỗn hợp khí bằng tổng các áp suất riêng phần,
$$ p = p_1 + p_2 + p_3 + \cdots . $$ {#eq:gas-dalton}
Với khí lí tưởng, ta thấy được vì sao. Đặt $n_i$ mol khí $i$ vào thể tích $V$. Áp suất riêng phần của nó là $p_i = n_i RT/V$, và tổng các $p_i$ là $nRT/V$, với $n$ là tổng lượng chất. Vậy mỗi khí chiếm trong áp suất một phần đúng bằng phần nó chiếm trong số phân tử:
$$ \frac{p_i}{p} = \frac{n_i}{n} = x_i , $$ {#eq:gas-partial}
trong đó $x_i$ là phần mol của khí $i$, tức tỉ lệ phân tử thuộc khí đó.

| Chất khí của không khí khô | Phần mol (%) | Áp suất riêng phần ở \qty{101.3}{kPa} (kPa) |
| --- | --- | --- |
| Nitơ | 78,08 | 79,1 |
| Ôxi | 20,95 | 21,2 |
| Argon | 0,93 | 0,94 |
| Cacbon điôxit | 0,04 | 0,04 |

Điều này quan trọng với cơ thể, vì phổi hấp thụ ôxi nhanh hay chậm là do áp suất riêng phần của ôxi. Áp suất của cả không khí chỉ có tác dụng qua áp suất riêng phần này. Vì thế những người leo núi ở @ex:gas-everest thấy rõ không khí loãng. Còn thợ lặn gặp giới hạn ở phía ngược lại.

::: example ex:gas-everest-oxygen (Ôxi trên đỉnh Everest)
Không khí trên đỉnh Everest có áp suất \qty{33.7}{kPa}. Phần mol ôxi của nó là 20,95 %, như ở mực nước biển. Trong phổi, không khí được làm ấm đến \qty{37}{°C} và bão hòa hơi nước, với áp suất riêng phần của hơi nước ở đó là \qty{6.3}{kPa}. Tìm áp suất riêng phần của ôxi trong không khí hít vào, ở mực nước biển và trên đỉnh núi.

*Giải.* Hơi nước chiếm \qty{6.3}{kPa} của áp suất, phần còn lại là không khí khô với 20,95 % ôxi. Ở mực nước biển
$$ p_\mathrm{O_2} = 0.2095 \times (\qty{101.3}{kPa} - \qty{6.3}{kPa}) = \qty{19.9}{kPa} , $$
và trên đỉnh núi $0{,}2095 \times (\qty{33.7}{kPa} - \qty{6.3}{kPa}) = \qty{5.7}{kPa}$.

*Kiểm tra.* Áp suất giảm 3,0 lần, nhưng ôxi trong phổi giảm 3,5 lần. Ở cả hai nơi hơi nước đều chiếm \qty{6.3}{kPa}, mà trên đỉnh núi đó là một phần lớn hơn. Với \qty{5.7}{kPa} ôxi, cơ thể chỉ sống được khi nằm nghỉ và sau nhiều tuần quen độ cao [@west1983].
:::

::: example ex:gas-diving (Lặn sâu bao nhiêu với không khí?)
Người thợ lặn thở không khí ở áp suất của nước quanh cô. Khi áp suất riêng phần của ôxi vượt quá khoảng \qty{160}{kPa}, ôxi có thể gây độc thần kinh và gây co giật. Tìm áp suất riêng phần của ôxi ở độ sâu \qty{40}{m} dưới biển, và độ sâu tại đó nó đạt \qty{160}{kPa}. Lấy $\rho g = \qty{10.1}{kPa/m}$ với nước biển.

*Giải.* Ở \qty{40}{m}, $p = \qty{101.3}{kPa} + 40 \times \qty{10.1}{kPa} = \qty{505}{kPa}$, và $p_\mathrm{O_2} = 0{,}2095 \times \qty{505}{kPa} = \qty{106}{kPa}$. Ôxi đạt \qty{160}{kPa} khi $p = \qty{160}{kPa}/0{,}2095 = \qty{764}{kPa}$, ở độ sâu
$$ h = \frac{\qty{764}{kPa} - \qty{101.3}{kPa}}{\qty{10.1}{kPa/m}} = \qty{66}{m} . $$
*Kiểm tra.* Ở \qty{66}{m}, áp suất gấp 7,5 lần ở mặt nước, và mỗi áp suất riêng phần cũng gấp chừng ấy. Thợ lặn xuống sâu hơn thì thở hỗn hợp ít ôxi hơn. Họ còn thay một phần nitơ bằng heli, vì nitơ ở áp suất riêng phần cao làm đầu óc mụ mẫm.
:::

## Hơi nước

Vì sao gương phòng tắm bị mờ sau khi tắm nước nóng? Hơi nước trong không khí cũng là một chất khí như mọi khí khác, có áp suất riêng phần riêng. Nhưng nó có mức trần. Ở mỗi nhiệt độ, áp suất riêng phần của hơi nước trên mặt nước chỉ lên được đến áp suất hơi bão hòa. Mức này là \qty{1.23}{kPa} ở \qty{10}{°C}, \qty{2.34}{kPa} ở \qty{20}{°C} và \qty{4.25}{kPa} ở \qty{30}{°C}. Làm lạnh hơi nước thì mức trần hạ xuống gặp nó. Dưới điểm sương, nơi hai bên bằng nhau, một phần hơi nước ngưng tụ. Độ ẩm tương đối của không khí là áp suất riêng phần của hơi nước chia cho áp suất hơi bão hòa.

Tắm xong, không khí trong phòng tắm ở \qty{30}{°C} và gần bão hòa, với khoảng \qty{4}{kPa} hơi nước. Tấm gương chỉ ở \qty{20}{°C}, nên nó làm lạnh lớp không khí sát mặt kính. Ở đó mức trần chỉ còn \qty{2.34}{kPa}, nên nước ngưng tụ trên kính và gương mờ đi. Lon nước lạnh vừa lấy ra khỏi tủ lạnh bị đọng hơi vào ngày ẩm cũng vì thế. Chương 12 giải thích vì sao mức trần tăng nhanh như vậy theo nhiệt độ.

## Một khí thực lí tưởng đến đâu?

Định luật khí lí tưởng coi phân tử là những chất điểm không bao giờ hút nhau. Phân tử thật thì có kích thước, và hút nhau khi đến gần. Nên định luật chỉ đúng trong giới hạn áp suất thấp. Khí thực cách nó bao xa? Ta so $pV$ với $nRT$. Hệ số nén
$$ Z = \frac{pV}{nRT} $$ {#eq:gas-compressibility}
bằng 1 với khí lí tưởng. Ở áp suất thấp, khí thực có $Z = 1 + Bp/(RT)$. Ở đây $B$ là hệ số virial thứ hai của @sec:tem-gas-thermometer, một thể tích cho mỗi mol. Người ta đo nó cho từng chất khí ở từng nhiệt độ [@dymond1980]. $B$ dương nghĩa là kích thước phân tử thắng thế, và khí khó nén hơn khí lí tưởng. $B$ âm nghĩa là lực hút giữa các phân tử thắng thế.

@fig:gas-real cho thấy $Z$ của năm chất khí ở \qty{0}{°C} đến \qty{1}{MPa}, gấp mười lần áp suất không khí. Phân tử heli và hiđrô hút nhau yếu, nên ở đó chúng nằm trên khí lí tưởng 0,5 % và 0,6 %. Nitơ và ôxi nằm dưới 0,5 % và 1,0 %. Cacbon điôxit nằm dưới tới 6,6 %. Phân tử của nó hút nhau mạnh, mạnh đến mức nén tới khoảng \qty{6}{MPa} là nó hóa lỏng ngay ở nhiệt độ phòng.

::: figure fig:gas-real {fig=t1-02-real-gases width=0.8}
Hệ số nén $Z = pV/(nRT)$ của năm chất khí ở \qty{0}{°C}, theo áp suất đến \qty{1}{MPa}. Các đường được tính từ hệ số virial thứ hai [@dymond1980]. Heli và hiđrô nằm trên khí lí tưởng ($Z = 1$, nét đứt), còn nitơ, ôxi và cacbon điôxit nằm dưới nó.
:::

Kích thước hay lực hút thắng là tùy nhiệt độ. Phân tử chạy nhanh thì lướt qua nhau trước khi lực hút kịp làm gì nhiều. Nên khi khí ấm lên, $B$ đổi dấu. Với nitơ, $B$ bằng \qty{-10.5}{cm^3/mol} ở \qty{0}{°C} và \qty{+6.2}{cm^3/mol} ở \qty{100}{°C}. Ở khoảng giữa, gần \qty{54}{°C}, lực hút và kích thước bù trừ nhau. Đó là nhiệt độ Boyle, nơi nitơ ở áp suất thấp tuân theo định luật Boyle tốt hơn ở bất cứ đâu. Nhiệt độ phòng nằm gần nó, nên không khí tuân theo định luật khí lí tưởng tốt đến vậy. Chương 13 xây dựng một phương trình trạng thái cho khí thực từ kích thước và lực hút của các phân tử.

::: check chk:gas-mixtures
1. Một bình chứa 2,0 mol nitơ và 0,5 mol ôxi ở áp suất tổng cộng \qty{500}{kPa}. Tìm áp suất riêng phần của mỗi chất khí.
2. Tìm áp suất riêng phần của argon trong không khí trên đỉnh Everest, ở \qty{33.7}{kPa}.
3. Một chất khí có $Z = 0{,}95$ ở một áp suất và nhiệt độ nào đó. Nó chiếm thể tích lớn hơn hay nhỏ hơn một khí lí tưởng?
4. Ở \qty{20}{°C}, áp suất riêng phần của hơi nước trong một căn phòng là \qty{1.17}{kPa}. Tìm độ ẩm tương đối.
:::
