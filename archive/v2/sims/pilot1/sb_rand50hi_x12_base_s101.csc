<?xml version='1.0' encoding='UTF-8'?>
<simconf version="2023090101">
  <simulation>
    <title>sb_rand50hi_x12_base_s101</title>
    <randomseed>101</randomseed>
    <motedelay_us>0</motedelay_us>
    <radiomedium>
      org.contikios.cooja.radiomediums.UDGM
      <transmitting_range>50.0</transmitting_range>
      <interference_range>100.0</interference_range>
      <success_ratio_tx>1.0</success_ratio_tx>
      <success_ratio_rx>1.0</success_ratio_rx>
    </radiomedium>
    <events>
      <logoutput>40000</logoutput>
    </events>
    <motetype>
      org.contikios.cooja.contikimote.ContikiMoteType
      <description>SDN server (v2)</description>
      <source>[CONFIG_DIR]/../../src_x12big/udp-server.c</source>
      <commands>$(MAKE) -j$(CPUS) udp-server.cooja TARGET=cooja</commands>
      <moteinterface>org.contikios.cooja.interfaces.Position</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.Battery</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiVib</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiMoteID</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiRS232</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiBeeper</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.IPAddress</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiRadio</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiButton</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiPIR</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiClock</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiLED</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiCFS</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiEEPROM</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.Mote2MoteRelations</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.MoteAttributes</moteinterface>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="55.0" y="75.0" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>1</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="215.0" y="75.0" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>2</id>
        </interface_config>
      </mote>
      </motetype>
    <motetype>
      org.contikios.cooja.contikimote.ContikiMoteType
      <description>SDN client (v2)</description>
      <source>[CONFIG_DIR]/../../src_x12big/udp-client.c</source>
      <commands>$(MAKE) -j$(CPUS) udp-client.cooja TARGET=cooja</commands>
      <moteinterface>org.contikios.cooja.interfaces.Position</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.Battery</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiVib</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiMoteID</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiRS232</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiBeeper</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.IPAddress</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiRadio</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiButton</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiPIR</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiClock</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiLED</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiCFS</moteinterface>
      <moteinterface>org.contikios.cooja.contikimote.interfaces.ContikiEEPROM</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.Mote2MoteRelations</moteinterface>
      <moteinterface>org.contikios.cooja.interfaces.MoteAttributes</moteinterface>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="60.60664014897774" y="2.6251372939698037" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>3</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="252.45862740463056" y="9.670098786751646" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>4</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="17.779084151453173" y="13.096310862363314" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>5</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="235.33005280334433" y="140.35085748185256" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>6</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="119.76664668175158" y="144.0648786117644" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>7</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="221.19466337966892" y="103.22911482944434" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>8</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="121.72314619933206" y="10.856084278641893" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>9</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="182.56334624158092" y="18.430536381582503" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>10</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="62.25197036389024" y="138.02612858249935" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>11</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="176.01626475686982" y="93.73647678007433" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>12</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="42.08852864044342" y="52.3519282950677" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>13</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="237.39842877408302" y="97.22135295252878" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>14</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="4.208269068096353" y="66.59981114747443" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>15</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="140.77572256662833" y="141.01840586145744" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>16</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="75.81752334114299" y="110.03965198178514" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>17</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="242.98229052707757" y="86.31919545354916" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>18</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="26.83424694250264" y="65.62198495832078" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>19</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="131.10236217195586" y="110.78271584613401" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>20</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="21.03493889678476" y="133.61052548804554" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>21</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="164.02303262673036" y="126.31564068370615" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>22</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="74.52579799899355" y="0.07489220486314174" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>23</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="146.77393714933274" y="134.85816724510494" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>24</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="74.88822237808088" y="144.16479789285506" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>25</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="202.10809728701489" y="115.58102780298421" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>26</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="36.4571525842338" y="127.0027541760866" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>27</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="264.9713867396012" y="120.34929463225171" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>28</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="33.541760109922826" y="56.42502356862727" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>29</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="248.03246576373405" y="95.76269961176837" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>30</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="11.176212508221255" y="131.6069178591924" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>31</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="215.94893464260608" y="122.38476538479115" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>32</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="38.18616050509306" y="10.553701016342748" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>33</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="152.60349628105206" y="21.34753938845786" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>34</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="9.809881961986726" y="51.92855963009088" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>35</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="222.75894444690823" y="137.40709235984178" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>36</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="119.97179856118188" y="84.26341254073903" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>37</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="224.2134707426197" y="147.0266169839205" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>38</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="6.543599078659879" y="147.91426009211057" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>39</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="219.9314701216265" y="37.52039380386024" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>40</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="126.22383661419254" y="148.96155035103052" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>41</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="205.54781487837545" y="135.5554398340859" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>42</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="48.528674097759605" y="59.76507983419267" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>43</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="96.25215583559556" y="130.62729872266885" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>45</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="40.2133261958848" y="25.545022632589504" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>47</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="125.82355891491028" y="134.27066733368702" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>49</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="66.95526940598167" y="24.33889797869371" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>51</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="36.87627497795699" y="111.67321037424674" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>53</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="35.02905567028841" y="67.62514604857243" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>55</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="85.09319995337958" y="115.62498075705219" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>57</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="110.46396288515285" y="67.88914379713901" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>59</id>
        </interface_config>
      </mote>
      <mote>
        <interface_config>
          org.contikios.cooja.interfaces.Position
          <pos x="124.06077693826228" y="98.75268079026269" />
        </interface_config>
        <interface_config>
          org.contikios.cooja.contikimote.interfaces.ContikiMoteID
          <id>61</id>
        </interface_config>
      </mote>
      </motetype>
  </simulation>
  <plugin>
    org.contikios.cooja.plugins.Visualizer
    <plugin_config>
      <moterelations>true</moterelations>
      <skin>org.contikios.cooja.plugins.skins.IDVisualizerSkin</skin>
      <skin>org.contikios.cooja.plugins.skins.GridVisualizerSkin</skin>
      <skin>org.contikios.cooja.plugins.skins.TrafficVisualizerSkin</skin>
      <skin>org.contikios.cooja.plugins.skins.UDGMVisualizerSkin</skin>
      <viewport>1.8974484832947767 0.0 0.0 1.8974484832947767 125.21136295704623 70.7142927005698</viewport>
    </plugin_config>
    <bounds x="1" y="1" height="400" width="400" z="1" />
  </plugin>
  <plugin>
    org.contikios.cooja.plugins.LogListener
    <plugin_config>
      <filter />
      <formatted_time />
      <coloring />
    </plugin_config>
    <bounds x="400" y="160" height="240" width="1308" />
  </plugin>
  <plugin>
    org.contikios.cooja.plugins.TimeLine
    <plugin_config>
      <mote>0</mote>
      <mote>1</mote>
      <mote>2</mote>
      <mote>3</mote>
      <mote>4</mote>
      <mote>5</mote>
      <mote>6</mote>
      <mote>7</mote>
      <mote>8</mote>
      <mote>9</mote>
      <mote>10</mote>
      <mote>11</mote>
      <mote>12</mote>
      <mote>13</mote>
      <mote>14</mote>
      <mote>15</mote>
      <showRadioRXTX />
      <showRadioHW />
      <showLEDs />
      <zoomfactor>500.0</zoomfactor>
    </plugin_config>
    <bounds x="0" y="759" height="166" width="1708" z="3" />
  </plugin>
  <plugin>
    org.contikios.cooja.plugins.Notes
    <plugin_config>
      <notes>Enter notes here</notes>
      <decorations>true</decorations>
    </plugin_config>
    <bounds x="400" y="0" height="160" width="1308" z="2" />
  </plugin>
<plugin>
    org.contikios.cooja.plugins.ScriptRunner
    <plugin_config>
      <script>
var CFG = {"EPOCH": 30, "WARMUP": 150, "J_TH": 0.9, "MARGIN": 0.02, "K": 1, "COOLDOWN": 240, "SETTLE": 60, "HOLD": 90, "LAMBDA": 0.02, "ALPHA": 0.5, "STALE": 120, "FAIL_DETECT": 30, "POLICY": "jain", "DR_TH": 0.2, "Q_TH": 8, "MU": 0.5, "BN_MIN": 0.3, "LAMBDA_BN": 0.1, "DNH": 1, "HOT_STRICT": 0, "EVAL": 90, "HARM_TOL": 0.1, "BL_TIME": 600, "MAX_FAIL": 2, "CALM": 300, "REVERT_HOLD": 5, "JAIN_CALM": 120, "KILL_ROOT": 2, "CTRL_FAIL_AT": 0, "FLIP_LOCAL": 0, "FLIP_EVERY": 0, "CLIENTS": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61], "FLIP_AT": 0, "KILL_AT": 0, "SDN": 0, "NAME": "sb_rand50hi_x12_base", "DURATION": 900, "LOG": "/home/ayhan/sdn-rpl/v2/results/pilot1/logs/sb_rand50hi_x12_base_s101.log"};
var out = new java.io.BufferedWriter(new java.io.FileWriter(CFG.LOG));
TIMEOUT(1020000);

var T = 0, nlines = 0, done = false;
var nodes = {}, rootCnt = {1: 0, 2: 0}, x = {1: 0, 2: 0}, rootAlive = {1: 0, 2: 0};
var holdUntil = {}, flipAck = {}, flipTry = {}, flipSent = {}, q = [];
var pins = {};
var bl = {}, nfail = 0, bnStop = false, calmSince = -1;
var nextEpoch = CFG.EPOCH, lastEpoch = 0, lockUntil = 0, nextCmd = 0, firstEpoch = true;
var moves = 0, flipDone = false, killDone = false, failed = false, killT = -1, failT = -1;
var KR = CFG.KILL_ROOT, SR = 3 - CFG.KILL_ROOT;   /* killed root, surviving root */
var ctrlDead = false, nextLocalFlip = CFG.FLIP_AT;

function pad(v, w) { var s = "" + v; while (s.length &lt; w) { s = "0" + s; } return s; }
function stamp(t) {
  var ms = Math.floor(t * 1000);
  return pad(Math.floor(ms / 60000), 2) + ":" + pad(Math.floor((ms % 60000) / 1000), 2) + "." + pad(ms % 1000, 3);
}
function logLine(idv, text) {
  out.write(stamp(T) + "\tID:" + idv + "\t" + text + "\n");
  nlines++;
  if (nlines % 200 == 0) { out.flush(); }
}
function f3(v) { return (Math.round(v * 1000) / 1000).toString(); }
function parse(s) {
  var o = {}, p = s.split(" ");
  for (var i = 1; i &lt; p.length; i++) {
    var e = p[i].indexOf("=");
    if (e &gt; 0) {
      var v = p[i].substring(e + 1);
      o[p[i].substring(0, e)] = /^-?[0-9]+$/.test(v) ? parseInt(v, 10) : v;
    }
  }
  return o;
}
function jain(a, b) { var q2 = a * a + b * b; return q2 &gt; 0 ? ((a + b) * (a + b)) / (2 * q2) : 1.0; }

function handle(m, idv) {
  if (idv == 1 || idv == 2) { rootAlive[idv] = T; }
  if (m.indexOf("TEL ") === 0) {
    var o = parse(m), s = o.src;
    if (!nodes[s]) { nodes[s] = {dag: 0, par: 0, etx: 0, alt: 0, aetx: 255, rate: 0, cnt: 0, last: 0,
                                 hop: 0, salt: 0, setx: 255, qn: 0, qsum: 0, qavg: 0, qd: -1, qd0: -1, dr: 0}; }
    var nd = nodes[s];
    nd.dag = o.dag; nd.par = o.par; nd.etx = o.etx; nd.alt = o.alt; nd.aetx = o.aetx;
    nd.hop = o.hop; nd.salt = o.salt; nd.setx = o.setx; nd.qsum += o.q; nd.qn++; nd.qd = o.qd;
    if (nd.qd0 &lt; 0) { nd.qd0 = o.qd; }
    nd.last = T; nd.cnt++;
    if (o.root == 1 || o.root == 2) { rootCnt[o.root]++; }
  } else if (m.indexOf("ACT ") === 0) {
    var a = parse(m);
    if (a.type === "LOAD") { flipAck[a.src] = true; }
    if (a.type === "PIN" &amp;&amp; a.res &lt; 0) {
      holdUntil[a.src] = T + 2 * CFG.EPOCH;
      delete pins[a.src];
      logLine(0, "PINFAIL node=" + a.src + " res=" + a.res);
    }
  }
}

function enqueue(root, text) { q.push({root: root, text: text}); }
function pump() {
  if (q.length &gt; 0 &amp;&amp; T &gt;= nextCmd) {
    var c = q.shift(), mt = sim.getMoteWithID(c.root);
    if (mt) { write(mt, c.text + "\n"); logLine(0, "TX root=" + c.root + " cmd=" + c.text); }
    nextCmd = T + 0.3;
  }
}

/* c dugumu a dugumunun alt agacinda mi (c == a dahil) */
function inSubtree(c, a) {
  var g = 20;
  while (c &amp;&amp; g-- &gt; 0) { if (c == a) { return true; } c = nodes[c] ? nodes[c].par : 0; }
  return false;
}
function subtreeList(c) {
  var res = [];
  for (var k in nodes) { if (inSubtree(parseInt(k, 10), c)) { res.push(parseInt(k, 10)); } }
  return res;
}
function subtreeRate(c) {
  var s = 0, l = subtreeList(c);
  for (var i = 0; i &lt; l.length; i++) { s += nodes[l[i]].rate; }
  return s;
}

function decide(J) {
  var o = x[1] &gt;= x[2] ? 1 : 2, u = 3 - o;
  var xs = {1: x[1], 2: x[2]}, chosen = [];
  for (var k = 0; k &lt; CFG.K; k++) {
    var best = null;
    for (var key in nodes) {
      var c = parseInt(key, 10), nd = nodes[key];
      if (nd.dag !== o || nd.alt === 0 || T - nd.last &gt; CFG.STALE) { continue; }
      if (holdUntil[c] &amp;&amp; T &lt; holdUntil[c]) { continue; }
      var a = nd.alt;
      var altDag = (a === u) ? u : (nodes[a] &amp;&amp; T - nodes[a].last &lt; CFG.STALE ? nodes[a].dag : 0);
      if (altDag !== u) { continue; }
      var conflict = false;
      for (var i = 0; i &lt; chosen.length; i++) {
        if (inSubtree(c, chosen[i].node) || inSubtree(chosen[i].node, c) || inSubtree(a, chosen[i].node)) { conflict = true; }
      }
      if (conflict || inSubtree(a, c)) { continue; }
      var S = subtreeRate(c);
      if (S &lt;= 0) { continue; }
      var Jn = jain(xs[o] - S, xs[u] + S);
      var dEtx = Math.max(0, (nd.aetx - nd.etx) / 16.0);
      var score = (Jn - jain(xs[o], xs[u])) - CFG.LAMBDA * dEtx;
      if (score &gt;= CFG.MARGIN &amp;&amp; (best === null || score &gt; best.score)) {
        best = {node: c, alt: a, S: S, Jn: Jn, score: score};
      }
    }
    if (best === null) { break; }
    xs[o] -= best.S; xs[u] += best.S;
    chosen.push(best);
  }
  for (var j = 0; j &lt; chosen.length; j++) {
    var b = chosen[j], sub = subtreeList(b.node);
    enqueue(o, "PIN " + b.node + " " + b.alt + " " + CFG.HOLD);
    pins[b.node] = {tgt: b.alt, sent: T, orig: nodes[b.node].par, t0: T, D0: sumDr(),
                    ev: (CFG.POLICY === "bn" &amp;&amp; CFG.DNH) ? true : false};
    for (var s2 = 0; s2 &lt; sub.length; s2++) { holdUntil[sub[s2]] = T + CFG.COOLDOWN; }
    moves++;
    logLine(0, "DEC node=" + b.node + " from=" + o + " to=" + u + " via=" + b.alt + " S=" + f3(b.S) +
               " J=" + f3(J) + " Jn=" + f3(b.Jn) + " score=" + f3(b.score));
  }
  if (chosen.length &gt; 0) { lockUntil = T + CFG.SETTLE; }
}

/* Darbogaz-duyarli politika (POLICY=bn): sicak dugum = kuyruk kaybi hizi &gt; DR_TH veya ort. kuyruk &gt; Q_TH */
function isHot(c) { var n = nodes[c]; return n ? (n.dr &gt; CFG.DR_TH || n.qavg &gt; CFG.Q_TH) : false; }
function pathHot(a) {
  var g = 20;
  while (a &amp;&amp; a != 1 &amp;&amp; a != 2 &amp;&amp; g-- &gt; 0) { if (isHot(a) || !nodes[a]) { return true; } a = nodes[a].par; }
  return false;
}
function hopOf(a) { return (a == 1 || a == 2) ? 0 : (nodes[a] ? nodes[a].hop : 99); }
function dagOf(a) { return (a == 1 || a == 2) ? a : (nodes[a] &amp;&amp; T - nodes[a].last &lt; CFG.STALE ? nodes[a].dag : 0); }
function hotList() {
  var h = [];
  for (var k in nodes) { var c = parseInt(k, 10); if (T - nodes[k].last &lt; CFG.STALE &amp;&amp; isHot(c)) { h.push(c); } }
  h.sort(function (p, r) { return nodes[r].dr - nodes[p].dr; });
  return h;
}
function decideBn(hot) {
  var chosen = [];
  for (var hi = 0; hi &lt; hot.length &amp;&amp; chosen.length &lt; CFG.K; hi++) {
    var h = hot[hi], best = null;
    for (var key in nodes) {
      var c = parseInt(key, 10), nd = nodes[key];
      if (c == h || !inSubtree(c, h) || T - nd.last &gt; CFG.STALE) { continue; }
      if (holdUntil[c] &amp;&amp; T &lt; holdUntil[c]) { continue; }
      var opts = [{a: nd.salt, e: nd.setx, kind: "same"}, {a: nd.alt, e: nd.aetx, kind: "oth"}];
      for (var oi = 0; oi &lt; 2; oi++) {
        var a = opts[oi].a;
        if (!a || a == nd.par || inSubtree(a, c) || inSubtree(a, h) || pathHot(a) || !dagOf(a)) { continue; }
        if (CFG.DNH &amp;&amp; bl[a] &amp;&amp; T &lt; bl[a]) { continue; }
        var conflict = false;
        for (var i = 0; i &lt; chosen.length; i++) {
          if (inSubtree(c, chosen[i].node) || inSubtree(chosen[i].node, c) || inSubtree(a, chosen[i].node)) { conflict = true; }
        }
        if (conflict) { continue; }
        var S = subtreeRate(c);
        if (S &lt;= 0) { continue; }
        var dh = hopOf(a) + 1 - nd.hop;
        var dEtx = Math.max(0, (opts[oi].e - nd.etx) / 16.0);
        var score = S * (1 - CFG.MU * Math.max(0, dh)) - CFG.LAMBDA_BN * dEtx;
        if (score &gt;= CFG.BN_MIN &amp;&amp; (best === null || score &gt; best.score)) {
          best = {node: c, alt: a, S: S, dh: dh, kind: opts[oi].kind, hot: h, score: score, from: nd.dag, to: dagOf(a)};
        }
      }
    }
    if (best !== null) { chosen.push(best); }
  }
  for (var j = 0; j &lt; chosen.length; j++) {
    var b = chosen[j], sub = subtreeList(b.node);
    enqueue(b.from, "PIN " + b.node + " " + b.alt + " " + CFG.HOLD);
    pins[b.node] = {tgt: b.alt, sent: T, orig: nodes[b.node].par, t0: T, D0: sumDr(), ev: CFG.DNH ? true : false};
    for (var s2 = 0; s2 &lt; sub.length; s2++) { holdUntil[sub[s2]] = T + CFG.COOLDOWN; }
    moves++;
    logLine(0, "DEC node=" + b.node + " from=" + b.from + " to=" + b.to + " via=" + b.alt + " S=" + f3(b.S) +
               " kind=" + b.kind + " hot=" + b.hot + " dh=" + b.dh + " score=" + f3(b.score) + " policy=bn");
  }
  if (chosen.length &gt; 0) { lockUntil = T + CFG.SETTLE; }
}

/* "Zarar verme" (DNH): hedef isinirsa veya toplam kuyruk kaybi artarsa geri al, hedefi kara listeye al;
   MAX_FAIL zararli hamleden sonra bn yonlendirmesini durdur (CALM sn sicak nokta yoksa sifirla) */
function sumDr() {
  var d = 0;
  for (var k in nodes) { if (T - nodes[k].last &lt; CFG.STALE) { d += nodes[k].dr; } }
  return d;
}
function revert(c, reason, nocount) {
  var p = pins[c], nd = nodes[c];
  delete pins[c];
  if (!p) { return; }
  if (nd &amp;&amp; nd.dag &amp;&amp; p.orig &amp;&amp; p.orig != p.tgt) { enqueue(nd.dag, "PIN " + c + " " + p.orig + " " + CFG.REVERT_HOLD); }
  bl[p.tgt] = T + CFG.BL_TIME;
  holdUntil[c] = T + CFG.COOLDOWN;
  if (!nocount) { nfail++; }
  logLine(0, "REVERT node=" + c + " via=" + p.tgt + " orig=" + p.orig + " reason=" + reason + " D0=" + f3(p.D0) +
             " D=" + f3(sumDr()) + " nfail=" + nfail);
  if (nfail &gt;= CFG.MAX_FAIL &amp;&amp; !bnStop) {
    bnStop = true; logLine(0, "BNSTOP nfail=" + nfail);
    for (var k in pins) { if (pins[k].ev) { revert(parseInt(k, 10), "stop", true); } }
  }
}
function checkHarm() {
  for (var k in pins) {
    var c = parseInt(k, 10), p = pins[k];
    if (!p) { continue; }
    if (CFG.DNH &amp;&amp; pathHot(p.tgt) &amp;&amp; (CFG.HOT_STRICT || sumDr() &gt; p.D0 * (1 + CFG.HARM_TOL) + 0.05)) {
      revert(c, "hotpath"); continue;
    }
    if (!CFG.DNH &amp;&amp; pathHot(p.tgt)) {
      logLine(0, "UNPIN node=" + c + " via=" + p.tgt + " reason=hotpath");
      delete pins[k]; holdUntil[c] = T + CFG.COOLDOWN; continue;
    }
    if (CFG.DNH &amp;&amp; p.ev &amp;&amp; T - p.t0 &gt;= CFG.EVAL) {
      var D = sumDr();
      if (D &gt; p.D0 * (1 + CFG.HARM_TOL) + 0.05) { revert(c, "harm"); }
      else { p.ev = false; logLine(0, "KEEP node=" + c + " via=" + p.tgt + " D0=" + f3(p.D0) + " D=" + f3(D)); }
    }
  }
}

/* Pin = kira (lease): HOLD sn gecerli, denetleyici her karar periyodunda yeniler.
   Denetleyici/kok susarsa yenileme durur ve dugum standart RPL'ye kendiliginden doner. */
function renewPins() {
  for (var k in pins) {
    var c = parseInt(k, 10), nd = nodes[c];
    if (T - pins[k].sent &lt; CFG.EPOCH - 1 || !nd || !nd.dag || T - nd.last &gt; CFG.STALE) { continue; }
    enqueue(nd.dag, "PIN " + c + " " + pins[k].tgt + " " + CFG.HOLD);
    pins[k].sent = T;
  }
}

function epoch() {
  var dt = T - lastEpoch;
  lastEpoch = T;
  if (dt &lt;= 0) { return; }
  for (var r = 1; r &lt;= 2; r++) {
    var inst = rootCnt[r] / dt;
    x[r] = firstEpoch ? inst : CFG.ALPHA * inst + (1 - CFG.ALPHA) * x[r];
    rootCnt[r] = 0;
  }
  for (var k in nodes) {
    var nd = nodes[k], ir = nd.cnt / dt;
    nd.rate = firstEpoch ? ir : CFG.ALPHA * ir + (1 - CFG.ALPHA) * nd.rate;
    nd.cnt = 0;
    if (nd.qd &gt;= 0 &amp;&amp; nd.qd0 &gt;= 0) {
      var idr = ((nd.qd - nd.qd0 + 65536) % 65536) / dt;
      nd.dr = CFG.ALPHA * idr + (1 - CFG.ALPHA) * nd.dr; nd.qd0 = nd.qd;
    }
    if (nd.qn &gt; 0) { nd.qavg = CFG.ALPHA * (nd.qsum / nd.qn) + (1 - CFG.ALPHA) * nd.qavg; }
    nd.qsum = 0; nd.qn = 0;
  }
  firstEpoch = false;
  var J = jain(x[1], x[2]);
  logLine(0, "CTL x1=" + f3(x[1]) + " x2=" + f3(x[2]) + " J=" + f3(J) + " moves=" + moves + " failed=" + (failed ? 1 : 0));
  var healthy = (T - rootAlive[1] &lt; 25) &amp;&amp; (T - rootAlive[2] &lt; 25);
  var hot = (CFG.POLICY === "bn") ? hotList() : [];
  for (var hh = 0; hh &lt; hot.length; hh++) {
    logLine(0, "HOT node=" + hot[hh] + " dr=" + f3(nodes[hot[hh]].dr) + " q=" + f3(nodes[hot[hh]].qavg));
  }
  if (CFG.POLICY === "bn" &amp;&amp; CFG.SDN &amp;&amp; healthy &amp;&amp; !failed) {
    checkHarm();
    if (hot.length &gt; 0) { calmSince = -1; }
    else if (calmSince &lt; 0) { calmSince = T; }
    else if (T - calmSince &gt;= CFG.CALM &amp;&amp; (nfail &gt; 0 || bnStop)) {
      nfail = 0; bnStop = false; logLine(0, "BNRESUME calm=" + f3(T - calmSince));
    }
  }
  var ready = CFG.SDN &amp;&amp; healthy &amp;&amp; !failed &amp;&amp; T &gt;= CFG.WARMUP &amp;&amp; T &gt;= lockUntil;
  if (ready &amp;&amp; hot.length &gt; 0) { if (!bnStop) { decideBn(hot); } }
  else if (ready &amp;&amp; J &lt; CFG.J_TH &amp;&amp; (CFG.POLICY !== "bn" ||
           (!bnStop &amp;&amp; calmSince &gt;= 0 &amp;&amp; T - calmSince &gt;= CFG.JAIN_CALM))) { decide(J); }
  if (CFG.SDN &amp;&amp; healthy &amp;&amp; !failed) { renewPins(); }
}

function sendLoad(c) {
  var root = (nodes[c] &amp;&amp; nodes[c].dag) ? nodes[c].dag : 1;
  enqueue(root, "LOAD " + c + " 1");
  flipTry[c] = (flipTry[c] || 0) + 1;
  flipSent[c] = T;
}
function startFlip() {
  flipDone = true;
  logLine(0, "EVENT flip loads");
  for (var i = 0; i &lt; CFG.CLIENTS.length; i++) { sendLoad(CFG.CLIENTS[i]); }
}
function retryFlip() {
  for (var i = 0; i &lt; CFG.CLIENTS.length; i++) {
    var c = CFG.CLIENTS[i];
    if (!flipAck[c] &amp;&amp; T - flipSent[c] &gt; 15 &amp;&amp; flipTry[c] &lt; 6) { sendLoad(c); }
  }
}
function killRoot() {
  killDone = true; killT = T;
  var mt = sim.getMoteWithID(KR);
  if (mt) { sim.removeMote(mt); }
  logLine(0, "EVENT kill root=" + KR);
}
function onFail() {
  failed = true; failT = T;
  pins = {};
  logLine(0, "FAIL_DETECT root=" + KR + " delay=" + f3(T - killT));
  if (!CFG.SDN) { return; }
  for (var k in nodes) {
    var nd = nodes[k], a = nd.alt;
    if (nd.dag === KR &amp;&amp; a !== 0 &amp;&amp; (a === SR || (nodes[a] &amp;&amp; nodes[a].dag === SR))) {
      enqueue(SR, "PIN " + k + " " + a + " " + CFG.HOLD);
    }
  }
}

function tick() {
  /* FLIP_LOCAL: the clients toggle their own load (firmware); the driver only marks the time */
  if (CFG.FLIP_LOCAL) {
    if (T &gt;= nextLocalFlip) { logLine(0, "EVENT flip local"); nextLocalFlip += CFG.FLIP_EVERY; }
  } else if (CFG.FLIP_AT &gt; 0 &amp;&amp; !flipDone &amp;&amp; T &gt;= CFG.FLIP_AT) { startFlip(); }
  if (flipDone) { retryFlip(); }
  if (CFG.KILL_AT &gt; 0 &amp;&amp; !killDone &amp;&amp; T &gt;= CFG.KILL_AT) { killRoot(); }
  /* Controller failure: decisions, lease renewals and queued commands all stop */
  if (CFG.CTRL_FAIL_AT &gt; 0 &amp;&amp; !ctrlDead &amp;&amp; T &gt;= CFG.CTRL_FAIL_AT) {
    ctrlDead = true; q = []; logLine(0, "EVENT ctrlfail pins=" + Object.keys(pins).join(","));
  }
  if (ctrlDead) { return; }
  if (killDone &amp;&amp; !failed &amp;&amp; T - rootAlive[KR] &gt; CFG.FAIL_DETECT) { onFail(); }
  if (T &gt;= nextEpoch) { epoch(); nextEpoch += CFG.EPOCH; }
  pump();
}

while (true) {
  T = time / 1000000;
  var m = String(msg);
  if (!done) {
    logLine(id, m);
    handle(m, id);
    tick();
    if (T &gt;= CFG.DURATION) {
      logLine(0, "SUMMARY scenario=" + CFG.NAME + " moves=" + moves + " x1=" + f3(x[1]) + " x2=" + f3(x[2]) +
                 " J=" + f3(jain(x[1], x[2])) + " fail_detect=" + (failT &lt; 0 ? -1 : f3(failT - killT)));
      out.flush(); out.close(); done = true;
      log.testOK();
    }
  }
  YIELD();
}
</script>
      <active>true</active>
    </plugin_config>
    <bounds x="610" y="1" height="400" width="600" z="0" />
  </plugin></simconf>